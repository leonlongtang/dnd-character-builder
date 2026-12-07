"""Seed the 2024 reference tables from Open5e v2 (``document__key=srd-2024``).

Run from ``backend/``: ``python -m app.dnd_seed.run``. Only this script writes reference data.
Each resource is fetched, parsed and upserted in its own transaction; rows are never deleted.
Exits non-zero and lists the failed resources if any resource fails.
"""

from __future__ import annotations

import asyncio
import sys
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import httpx
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.config import get_settings
from app.db import models
from app.dnd_seed import parsers

PAGE_LIMIT = 500
MAX_RETRIES = 3
BACKOFF_SECONDS = 1.0


@dataclass(frozen=True)
class Resource:
    name: str
    path: str
    model: type
    parse: Callable[[dict], Any]
    filter_param: str = "document__key"
    filter_value: str | None = parsers.KEY_PREFIX.rstrip("_")  # None: fetch every document


# items/ ignores document__key, so it needs document__key__in.
RESOURCES = [
    Resource("species", "species/", models.RefSpecies, parsers.parse_species),
    Resource("classes", "classes/", models.RefClass, parsers.parse_class),
    # Third-party 2014 subclasses, converted to the 2024 classes (needs the classes above).
    Resource("legacy subclasses", "classes/", models.RefClass, parsers.parse_legacy_subclass, filter_value=None),
    Resource("backgrounds", "backgrounds/", models.RefBackground, parsers.parse_background),
    Resource("feats", "feats/", models.RefFeat, parsers.parse_feat),
    Resource("spells", "spells/", models.RefSpell, parsers.parse_spell),
    Resource("items", "items/", models.RefItem, parsers.parse_armor, "document__key__in"),
]


async def _get_json(client: httpx.AsyncClient, url: str, params: dict | None, backoff: float) -> dict:
    """GET with up to MAX_RETRIES retries (exponential backoff) on network errors and 5xx."""
    for attempt in range(MAX_RETRIES + 1):
        try:
            resp = await client.get(url, params=params)
            if resp.status_code >= 500:
                raise httpx.HTTPStatusError(f"{resp.status_code} from {url}", request=resp.request, response=resp)
            resp.raise_for_status()
            return resp.json()
        except (httpx.TransportError, httpx.HTTPStatusError) as e:
            retryable = isinstance(e, httpx.TransportError) or e.response.status_code >= 500
            if not retryable or attempt == MAX_RETRIES:
                raise
            await asyncio.sleep(backoff * 2**attempt)
    raise AssertionError("unreachable")


async def fetch_all(client: httpx.AsyncClient, base: str, res: Resource, backoff: float = BACKOFF_SECONDS) -> list[dict]:
    """All records of a resource, following ``next`` even though limit=500 should return one page."""
    url: str | None = f"{base}/{res.path}"
    params: dict | None = {"limit": PAGE_LIMIT}
    if res.filter_value:
        params[res.filter_param] = res.filter_value
    records: list[dict] = []
    while url:
        page = await _get_json(client, url, params, backoff)
        records.extend(page["results"])
        url, params = page.get("next"), None  # `next` is a full URL with its query string
    return records


async def _upsert(session: AsyncSession, model: type, rows: list[dict]) -> tuple[int, int]:
    """Insert or update rows by key. Returns (inserted, updated). Never deletes."""
    inserted = updated = 0
    for row in rows:
        existing = await session.get(model, row["key"])
        if existing is None:
            session.add(model(**row))
            inserted += 1
        else:
            for k, v in row.items():
                setattr(existing, k, v)
            updated += 1
    return inserted, updated


def _row(parsed: Any, with_subclass: bool = False) -> dict:
    row = {"key": parsed.key, "name": parsed.name, "data": parsed.model_dump(mode="json")}
    if with_subclass:
        row["subclass_of"] = parsed.subclass_of
    return row


async def seed_resource(
    client: httpx.AsyncClient,
    factory: async_sessionmaker[AsyncSession],
    base: str,
    res: Resource,
    backoff: float = BACKOFF_SECONDS,
) -> str:
    """Fetch, parse and upsert one resource in one transaction. Returns a summary line."""
    records = await fetch_all(client, base, res, backoff)
    parsed = [p for p in map(res.parse, records) if p is not None]
    rows = [_row(p, res.model is models.RefClass) for p in parsed]
    async with factory() as session:
        async with session.begin():
            ins, upd = await _upsert(session, res.model, rows)
    return f"{res.name}: {len(rows)} fetched, {ins} inserted, {upd} updated"


async def build_class_spells(factory: async_sessionmaker[AsyncSession]) -> str:
    """Rebuild ref_class_spells from the spells' class lists (upsert; class rows are never deleted)."""
    from sqlalchemy import select

    async with factory() as session:
        async with session.begin():
            by_class: dict[str, list[str]] = {}
            for spell in (await session.execute(select(models.RefSpell))).scalars():
                for class_key in spell.data["class_keys"]:
                    by_class.setdefault(class_key, []).append(spell.key)
            rows = [{"class_key": k, "spell_keys": sorted(v)} for k, v in sorted(by_class.items())]
            for row in rows:
                existing = await session.get(models.RefClassSpells, row["class_key"])
                if existing is None:
                    session.add(models.RefClassSpells(**row))
                else:
                    existing.spell_keys = row["spell_keys"]
    return f"class_spells: {len(rows)} classes"


async def run_seed(
    factory: async_sessionmaker[AsyncSession],
    base: str,
    transport: httpx.AsyncBaseTransport | None = None,
    backoff: float = BACKOFF_SECONDS,
) -> list[str]:
    """Seed every resource. Prints a summary per resource. Returns the names of failed resources."""
    failed: list[str] = []
    async with httpx.AsyncClient(transport=transport, timeout=30.0, follow_redirects=True) as client:
        for res in RESOURCES:
            try:
                print(await seed_resource(client, factory, base, res, backoff))
            except Exception as e:  # one failing resource must not stop the others
                failed.append(res.name)
                print(f"{res.name}: FAILED ({type(e).__name__}: {e})", file=sys.stderr)
    try:
        print(await build_class_spells(factory))
    except Exception as e:
        failed.append("class_spells")
        print(f"class_spells: FAILED ({type(e).__name__}: {e})", file=sys.stderr)
    return failed


async def _main() -> int:
    from app.db import base as db_base

    db_base.init_async_engine()
    assert db_base.async_session_factory is not None
    failed = await run_seed(db_base.async_session_factory, get_settings().OPEN5E_BASE)
    if failed:
        print(f"Seed failed for: {', '.join(failed)}", file=sys.stderr)
        return 1
    print("Seed complete.")
    return 0


def main() -> None:
    sys.exit(asyncio.run(_main()))


if __name__ == "__main__":
    main()
