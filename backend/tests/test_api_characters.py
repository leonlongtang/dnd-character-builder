"""Contract tests for /characters: preview, create, get, list, patch, delete, drafts."""
import sys
from pathlib import Path

import pytest_asyncio

sys.path.insert(0, str(Path(__file__).parent / "rules"))
from builders import build, build_level, level_up, make_ref  # noqa: E402

from app.db import models  # noqa: E402
from app.services.rules.contracts import RefArmor  # noqa: E402

TABLES = {
    "species": models.RefSpecies, "backgrounds": models.RefBackground, "feats": models.RefFeat,
    "spells": models.RefSpell, "armor": models.RefItem,
}


@pytest_asyncio.fixture(autouse=True)
async def seeded(session_factory):
    ref = make_ref()
    for k, n, b, shield in [("chain-mail", "Chain Mail", 16, False), ("shield", "Shield", 2, True)]:
        ref.armor["srd-2024_" + k] = RefArmor(key="srd-2024_" + k, name=n, ac_base=b, is_shield=shield)
    async with session_factory() as s:
        for attr, table in TABLES.items():
            for obj in getattr(ref, attr).values():
                s.add(table(key=obj.key, name=obj.name, data=obj.model_dump()))
        for obj in ref.classes.values():
            s.add(models.RefClass(key=obj.key, name=obj.name, data=obj.model_dump(), subclass_of=obj.subclass_of))
        await s.commit()


async def _user(client, name):
    r = await client.post("/users", json={"username": name})
    return {"X-User-Id": r.json()["data"]["id"]}


async def _campaign(client, dm):
    r = await client.post("/campaigns", json={"name": "Camp"}, headers=dm)
    return r.json()["data"]["id"]


def _body(**override):
    body = build(**override).model_dump(mode="json")
    return body


async def _create(client, headers, campaign_id=None, **override):
    body = _body(**override)
    if campaign_id:
        body["campaign_id"] = campaign_id
    return await client.post("/characters", json=body, headers=headers)


REF = make_ref()


def _full(level, cls="fighter"):
    return build_level(cls, level, REF).model_dump(mode="json")


# ---------------------------------------------------------------- preview


async def test_preview_complete_draft_returns_sheet(client):
    r = await client.post("/characters/preview", json=_body())
    assert r.status_code == 200
    data = r.json()["data"]
    assert data["errors"] == []
    assert data["sheet"]["name"] == "T"
    assert data["sheet"]["level"] == 1
    assert data["pending"]["class_options"] == []


async def test_preview_partial_draft_has_null_sheet_and_pending(client):
    r = await client.post("/characters/preview", json={"class_key": "srd-2024_wizard"})
    data = r.json()["data"]
    assert data["sheet"] is None
    assert data["pending"]["class_options"]


async def test_preview_reports_errors_with_paths(client):
    body = _body()
    body["level_1_choices"]["skills"] = ["Athletics", "Nonsense"]
    data = (await client.post("/characters/preview", json=body)).json()["data"]
    assert any(e["path"] == "level_1_choices.skills" for e in data["errors"])


async def test_preview_with_levels_derives_sheet(client):
    body = _full(2)
    data = (await client.post("/characters/preview", json=body)).json()["data"]
    assert data["errors"] == []
    assert data["sheet"]["level"] == 2


# ---------------------------------------------------------------- create


async def test_create_returns_201_with_sheet(client):
    h = await _user(client, "p1")
    r = await _create(client, h)
    assert r.status_code == 201
    data = r.json()["data"]
    assert data["choices"]["class_key"] == "srd-2024_fighter"
    assert data["sheet"]["max_hp"] > 0
    assert data["user_id"] == h["X-User-Id"]


async def test_create_invalid_returns_400_rule_errors(client):
    h = await _user(client, "p1")
    body = _body()
    body["level_1_choices"]["skills"] = []
    r = await client.post("/characters", json=body, headers=h)
    assert r.status_code == 400
    errors = r.json()["detail"]["errors"]
    assert errors and set(errors[0]) == {"path", "code", "message"}
    assert any(e["path"] == "level_1_choices.skills" for e in errors)


async def test_create_with_invalid_levels_is_400(client):
    h = await _user(client, "p1")
    body = _body()
    body["levels"] = [{"level": 2, "asi": {"str": 5}}]
    r = await client.post("/characters", json=body, headers=h)
    assert r.status_code == 400
    assert r.json()["detail"]["errors"]


async def test_create_requires_user_header(client):
    r = await client.post("/characters", json=_body())
    assert r.status_code == 401


async def test_create_missing_required_field_is_422(client):
    h = await _user(client, "p1")
    r = await client.post("/characters", json={"name": "x"}, headers=h)
    assert r.status_code == 422


# ---------------------------------------------------------------- get / list


async def test_get_and_list_by_campaign(client):
    h = await _user(client, "p1")
    camp = await _campaign(client, h)
    cid = (await _create(client, h, campaign_id=camp)).json()["data"]["id"]
    await _create(client, h)  # other campaign (none)

    r = await client.get(f"/characters/{cid}")
    data = r.json()["data"]
    assert data["id"] == cid and data["sheet"] and "pending" in data and data["choices"]["name"] == "T"

    r = await client.get("/characters", params={"campaign_id": camp})
    assert [x["id"] for x in r.json()["data"]] == [cid]
    assert len((await client.get("/characters")).json()["data"]) == 2


async def test_get_unknown_is_404(client):
    r = await client.get("/characters/00000000-0000-0000-0000-000000000000")
    assert r.status_code == 404


# ---------------------------------------------------------------- patch


async def test_patch_name_details_and_hp(client):
    h = await _user(client, "p1")
    created = (await _create(client, h)).json()["data"]
    cid, max_hp = created["id"], created["sheet"]["max_hp"]
    r = await client.patch(
        f"/characters/{cid}",
        json={"name": "Renamed", "details": {"alignment": "Neutral"}, "current_hp": 3},
        headers=h,
    )
    assert r.status_code == 200
    data = r.json()["data"]
    assert data["choices"]["name"] == "Renamed"
    assert data["choices"]["details"]["alignment"] == "Neutral"
    assert data["sheet"]["current_hp"] == 3
    assert data["choices"]["hp_lost"] == max_hp - 3


async def test_patch_hp_is_clamped(client):
    h = await _user(client, "p1")
    created = (await _create(client, h)).json()["data"]
    cid, max_hp = created["id"], created["sheet"]["max_hp"]
    r = await client.patch(f"/characters/{cid}", json={"current_hp": 999}, headers=h)
    assert r.json()["data"]["sheet"]["current_hp"] == max_hp
    assert r.json()["data"]["choices"]["hp_lost"] == 0
    r = await client.patch(f"/characters/{cid}", json={"current_hp": -5}, headers=h)
    assert r.json()["data"]["sheet"]["current_hp"] == 0
    assert r.json()["data"]["choices"]["hp_lost"] == max_hp


async def test_patch_cannot_change_rule_choices(client):
    h = await _user(client, "p1")
    cid = (await _create(client, h)).json()["data"]["id"]
    for field, value in (("class_key", "srd-2024_wizard"), ("base_scores", {}), ("level_1_choices", {}), ("hp_lost", 0)):
        r = await client.patch(f"/characters/{cid}", json={field: value}, headers=h)
        assert r.status_code == 422, field
    got = (await client.get(f"/characters/{cid}")).json()["data"]
    assert got["choices"]["class_key"] == "srd-2024_fighter"


async def test_patch_requires_owner(client):
    owner, other = await _user(client, "p1"), await _user(client, "p2")
    cid = (await _create(client, owner)).json()["data"]["id"]
    assert (await client.patch(f"/characters/{cid}", json={"name": "x"}, headers=other)).status_code == 403
    assert (await client.patch(f"/characters/{cid}", json={"name": "x"})).status_code == 401
    assert (await client.get(f"/characters/{cid}")).json()["data"]["choices"]["name"] == "T"


# ---------------------------------------------------------------- delete


async def test_delete_requires_owner_then_deletes(client):
    owner, other = await _user(client, "p1"), await _user(client, "p2")
    cid = (await _create(client, owner)).json()["data"]["id"]
    assert (await client.delete(f"/characters/{cid}", headers=other)).status_code == 403
    assert (await client.get(f"/characters/{cid}")).status_code == 200
    assert (await client.delete(f"/characters/{cid}", headers=owner)).status_code == 200
    assert (await client.get(f"/characters/{cid}")).status_code == 404
    assert (await client.delete(f"/characters/{cid}", headers=owner)).status_code == 404


# ---------------------------------------------------------------- drafts


async def test_draft_save_get_replace_delete(client):
    h = await _user(client, "p1")
    camp = await _campaign(client, h)
    q = {"campaign_id": camp}
    assert (await client.get("/characters/draft", params=q, headers=h)).status_code == 404

    r = await client.post("/characters/draft", params=q, json={"class_key": "srd-2024_wizard"}, headers=h)
    assert r.status_code == 200
    r = await client.post("/characters/draft", params=q, json={"name": "Aria"}, headers=h)
    got = (await client.get("/characters/draft", params=q, headers=h)).json()["data"]
    assert got["name"] == "Aria" and got["class_key"] is None  # replaced, not merged

    assert (await client.delete("/characters/draft", params=q, headers=h)).status_code == 200
    assert (await client.get("/characters/draft", params=q, headers=h)).status_code == 404
    assert (await client.delete("/characters/draft", params=q, headers=h)).status_code == 404


async def test_drafts_are_per_user_and_campaign(client):
    a, b = await _user(client, "p1"), await _user(client, "p2")
    camp = await _campaign(client, a)
    await client.post("/characters/draft", params={"campaign_id": camp}, json={"name": "A"}, headers=a)
    assert (await client.get("/characters/draft", params={"campaign_id": camp}, headers=b)).status_code == 404


async def test_draft_unknown_campaign_is_404(client):
    h = await _user(client, "p1")
    r = await client.post(
        "/characters/draft", params={"campaign_id": "00000000-0000-0000-0000-000000000000"}, json={}, headers=h
    )
    assert r.status_code == 404


async def test_create_unknown_campaign_is_404(client):
    h = await _user(client, "nc1")
    r = await _create(client, h, campaign_id="00000000-0000-0000-0000-000000000000")
    assert r.status_code == 404


async def test_patch_whitespace_name_is_422(client):
    h = await _user(client, "ws1")
    cid = (await _create(client, h)).json()["data"]["id"]
    r = await client.patch(f"/characters/{cid}", json={"name": "   "}, headers=h)
    assert r.status_code == 422
    r = await client.patch(f"/characters/{cid}", json={"name": "  Bob "}, headers=h)
    assert r.json()["data"]["choices"]["name"] == "Bob"


# ---------------------------------------------------------------- level-up


async def test_level_up_step_by_step_equals_create_at_level(client):
    h = await _user(client, "p1")
    target = build_level("fighter", 5, REF)
    body = _body()
    cid = (await client.post("/characters", json=body, headers=h)).json()["data"]["id"]
    for lv in target.levels:
        r = await client.post(f"/characters/{cid}/level-up", json=lv.model_dump(mode="json"), headers=h)
        assert r.status_code == 200, r.text
        assert r.json()["data"]["sheet"]["level"] == lv.level
    stepped = (await client.get(f"/characters/{cid}")).json()["data"]
    assert stepped["pending"]["next_level"] == 6

    r = await client.post("/characters", json=target.model_dump(mode="json"), headers=h)
    assert r.status_code == 201, r.text
    direct = r.json()["data"]
    assert direct["sheet"] == stepped["sheet"]
    assert direct["choices"] == stepped["choices"]


async def test_level_up_one_to_four_wizard_with_subclass(client):
    h = await _user(client, "p1")
    target = build_level("wizard", 4, REF)
    base = target.model_copy(update={"levels": [], "subclass_key": None})
    cid = (await client.post("/characters", json=base.model_dump(mode="json"), headers=h)).json()["data"]["id"]
    for lv in target.levels:
        r = await client.post(f"/characters/{cid}/level-up", json=lv.model_dump(mode="json"), headers=h)
        assert r.status_code == 200, r.text
    got = (await client.get(f"/characters/{cid}")).json()["data"]
    assert got["sheet"]["level"] == 4
    assert got["choices"]["subclass_key"] == target.subclass_key


async def test_level_up_invalid_rejected_and_not_saved(client):
    h = await _user(client, "p1")
    cid = (await client.post("/characters", json=_body(), headers=h)).json()["data"]["id"]
    r = await client.post(f"/characters/{cid}/level-up", json={"level": 2, "asi": {"str": 2}}, headers=h)
    assert r.status_code == 400
    assert r.json()["detail"]["errors"]
    got = (await client.get(f"/characters/{cid}")).json()["data"]
    assert got["choices"]["levels"] == []
    assert got["sheet"]["level"] == 1


async def test_level_up_owner_only_and_missing(client):
    h = await _user(client, "p1")
    other = await _user(client, "p2")
    cid = (await client.post("/characters", json=_body(), headers=h)).json()["data"]["id"]
    lv = build_level("fighter", 2, REF).levels[0].model_dump(mode="json")
    assert (await client.post(f"/characters/{cid}/level-up", json=lv, headers=other)).status_code == 403
    missing = "00000000-0000-0000-0000-000000000000"
    assert (await client.post(f"/characters/{missing}/level-up", json=lv, headers=h)).status_code == 404


async def test_level_20_cannot_level_up(client):
    h = await _user(client, "p1")
    target = build_level("fighter", 20, REF)
    r = await client.post("/characters", json=target.model_dump(mode="json"), headers=h)
    assert r.status_code == 201, r.text
    cid = r.json()["data"]["id"]
    assert r.json()["data"]["pending"]["next_level"] is None
    r = await client.post(f"/characters/{cid}/level-up", json={"level": 20}, headers=h)
    assert r.status_code == 400
    assert r.json()["detail"]["errors"][0]["code"] == "too_many_levels"
