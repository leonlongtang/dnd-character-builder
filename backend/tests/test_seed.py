"""Seed run against saved Open5e fixtures through a mocked transport, into an in-memory DB."""

import json
from pathlib import Path

import httpx
import pytest
from sqlalchemy import func, select

from app.db import models
from app.dnd_seed import run as seed

FIXTURES = Path(__file__).parent / "fixtures" / "open5e"
BASE = "https://open5e.test/v2"


def fixture(name: str) -> dict:
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


def handler_for(calls: list[httpx.Request] | None = None, fail: set[str] | None = None):
    def handler(request: httpx.Request) -> httpx.Response:
        if calls is not None:
            calls.append(request)
        name = request.url.path.rstrip("/").rsplit("/", 1)[-1]
        if fail and name in fail:
            return httpx.Response(503)
        return httpx.Response(200, json=fixture(name))

    return handler


async def run(session_factory, handler) -> list[str]:
    return await seed.run_seed(session_factory, BASE, httpx.MockTransport(handler), backoff=0)


async def count(session_factory, model) -> int:
    async with session_factory() as s:
        return (await s.execute(select(func.count()).select_from(model))).scalar_one()


async def test_seed_fills_all_tables(session_factory, capsys):
    calls: list[httpx.Request] = []
    assert await run(session_factory, handler_for(calls)) == []
    for model, name in [
        (models.RefSpecies, "species"),
        (models.RefClass, "classes"),
        (models.RefBackground, "backgrounds"),
        (models.RefFeat, "feats"),
        (models.RefSpell, "spells"),
    ]:
        assert await count(session_factory, model) == len(fixture(name)["results"])
    assert await count(session_factory, models.RefItem) > 0
    async with session_factory() as s:
        subs = (await s.execute(select(models.RefClass).where(models.RefClass.subclass_of.is_not(None)))).scalars().all()
        assert subs and all(c.subclass_of.startswith("srd-2024_") for c in subs)
        class_spells = {r.class_key: r.spell_keys for r in (await s.execute(select(models.RefClassSpells))).scalars()}
    assert class_spells
    spell = fixture("spells")["results"][0]
    for c in spell["classes"]:
        assert spell["key"] in class_spells[c["key"]]
    # filters and paging
    by_name = {r.url.path.rstrip("/").rsplit("/", 1)[-1]: r.url.params for r in calls}
    assert by_name["species"]["document__key"] == "srd-2024" and by_name["species"]["limit"] == "500"
    assert by_name["items"]["document__key__in"] == "srd-2024" and "document__key" not in by_name["items"]
    class_filters = [r.url.params.get("document__key") for r in calls if r.url.path.rstrip("/").endswith("classes")]
    assert sorted(class_filters, key=str) == [None, "srd-2024"]  # legacy subclasses fetch every document
    out = capsys.readouterr().out
    assert "species: 9 fetched" in out and "class_spells:" in out


async def test_idempotent(session_factory):
    await run(session_factory, handler_for())
    before = {m: await count(session_factory, m) for m in (models.RefSpecies, models.RefClass, models.RefSpell, models.RefClassSpells)}
    assert await run(session_factory, handler_for()) == []
    after = {m: await count(session_factory, m) for m in before}
    assert before == after


async def test_never_deletes_rows(session_factory):
    await run(session_factory, handler_for())
    async with session_factory() as s:
        s.add(models.RefFeat(key="srd-2024_extra", name="Extra", data={}))
        await s.commit()
    await run(session_factory, handler_for())
    async with session_factory() as s:
        assert await s.get(models.RefFeat, "srd-2024_extra") is not None


async def test_503_then_200_retries(session_factory):
    attempts = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.rstrip("/").endswith("species"):
            attempts["n"] += 1
            if attempts["n"] == 1:
                return httpx.Response(503)
        return handler_for()(request)

    assert await run(session_factory, handler) == []
    assert attempts["n"] == 2
    assert await count(session_factory, models.RefSpecies) == 9


async def test_network_error_retries(session_factory):
    attempts = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.rstrip("/").endswith("feats"):
            attempts["n"] += 1
            if attempts["n"] < 3:
                raise httpx.ConnectError("boom", request=request)
        return handler_for()(request)

    assert await run(session_factory, handler) == []
    assert attempts["n"] == 3


async def test_permanent_failure_reports_resource_and_keeps_others(session_factory, capsys):
    failed = await run(session_factory, handler_for(fail={"feats"}))
    assert failed == ["feats"]
    assert await count(session_factory, models.RefFeat) == 0
    assert await count(session_factory, models.RefSpecies) == 9
    assert "feats: FAILED" in capsys.readouterr().err


async def test_4xx_is_not_retried(session_factory):
    calls = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(404)

    n = len(seed.RESOURCES)
    assert len(await run(session_factory, handler)) == n
    assert len(calls) == n


async def test_follows_next(session_factory):
    page1 = fixture("species")
    half = len(page1["results"]) // 2
    first = {**page1, "results": page1["results"][:half], "next": f"{BASE}/species/?page=2"}
    second = {**page1, "results": page1["results"][half:], "next": None}

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.rstrip("/").endswith("species"):
            return httpx.Response(200, json=second if request.url.params.get("page") == "2" else first)
        return handler_for()(request)

    assert await run(session_factory, handler) == []
    assert await count(session_factory, models.RefSpecies) == 9


def test_main_exits_nonzero_on_failure(monkeypatch):
    async def fake_main() -> int:
        return 1

    monkeypatch.setattr(seed, "_main", fake_main)
    with pytest.raises(SystemExit) as e:
        seed.main()
    assert e.value.code == 1
