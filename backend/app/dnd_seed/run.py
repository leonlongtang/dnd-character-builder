"""
Seed script: fetch all D&D SRD data from dnd5eapi.co and upsert into reference tables.

Run from backend/ with venv activated:
  python -m app.dnd_seed.run

Requires: DATABASE_URL set (and migrations applied: alembic upgrade head).
Uses: DndApiClient (app.dnd_client) and RESOURCE_KEY_TO_MODEL (app.db.models).
Only the seed script writes to reference tables; the API reads from them at runtime.
"""
import asyncio
import json
import logging
from typing import Any, Type

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.db import base as db_base
from app.db.models import DndClassSpellList, DndClasses, RESOURCE_KEY_TO_MODEL
from app.dnd_client import DndApiClient, DndApiError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


async def upsert_resource(
    session: AsyncSession,
    model_class: Type[Any],
    items: list[dict[str, Any]],
) -> int:
    """
    Upsert items into the given reference table. Each item must have index, name, data.
    Returns the number of rows upserted.
    """
    count = 0
    for item in items:
        idx = item.get("index")
        name = item.get("name") or idx
        data = item.get("data")
        if not idx or data is None:
            logger.warning("Skipping item missing index or data: %s", item)
            continue
        stmt = select(model_class).where(model_class.index == idx)
        result = await session.execute(stmt)
        row = result.scalar_one_or_none()
        if row:
            row.name = name
            row.data = data
        else:
            session.add(model_class(index=idx, name=name, data=data))
        count += 1
    await session.commit()
    return count


async def run_seed() -> None:
    """Fetch each resource from the API and upsert into the corresponding table."""
    settings = get_settings()
    db_base.init_async_engine()
    if db_base.async_session_factory is None:
        raise RuntimeError("init_async_engine did not create session factory")
    client = DndApiClient(base_url=settings.DND_API_BASE)
    total_rows = 0
    errors: list[str] = []
    for resource_key, model_class in RESOURCE_KEY_TO_MODEL.items():
        try:
            logger.info("Fetching %s...", resource_key)
            items = await client.get_all(resource_key, skip_missing=True)
            async with db_base.async_session_factory() as session:
                count = await upsert_resource(session, model_class, items)
            total_rows += count
            logger.info("  %s: %d rows", resource_key, count)
        except DndApiError as e:
            errors.append(f"{resource_key}: {e}")
            logger.warning("  %s failed: %s", resource_key, e)
        except Exception as e:
            errors.append(f"{resource_key}: {e}")
            logger.exception("  %s error", resource_key)
    # Seed class spell lists (classes that have a "spells" URL in their data)
    # SQLite can return JSON columns as strings; parse so we always have a dict.
    def _class_data_as_dict(raw: Any) -> dict[str, Any] | None:
        if isinstance(raw, dict):
            return raw
        if isinstance(raw, str):
            try:
                parsed = json.loads(raw)
                return parsed if isinstance(parsed, dict) else None
            except (json.JSONDecodeError, TypeError):
                return None
        return None

    try:
        async with db_base.async_session_factory() as session:
            stmt = select(DndClasses)
            result = await session.execute(stmt)
            classes = result.scalars().all()
            for row in classes:
                data = _class_data_as_dict(row.data)
                spells_path = data.get("spells") if data else None
                if not spells_path or not isinstance(spells_path, str):
                    logger.debug("  Class %s: no spells URL in data, skipping", row.index)
                    continue
                # Path from API is e.g. "/api/2014/classes/wizard/spells" -> "classes/wizard/spells"
                path = spells_path.replace("/api/2014", "").strip("/")
                if not path:
                    continue
                try:
                    data = await client.get_json(path)
                    results = data.get("results") if isinstance(data, dict) else None
                    if not isinstance(results, list):
                        continue
                    spell_indices = [r.get("index") for r in results if isinstance(r, dict) and r.get("index")]
                    # Explicit upsert: load existing row or add new one (clearer than merge with JSON column).
                    existing = await session.get(DndClassSpellList, row.index)
                    if existing:
                        existing.spell_indices = spell_indices
                    else:
                        session.add(DndClassSpellList(class_index=row.index, spell_indices=spell_indices))
                    logger.info("  Class spells %s: %d spells", row.index, len(spell_indices))
                except DndApiError as e:
                    logger.warning("  Class spells %s failed: %s", row.index, e)
            await session.commit()
        logger.info("Class spell lists seeded.")
    except Exception as e:
        logger.exception("Class spell list seed failed: %s", e)

    if errors:
        logger.warning("Some resources failed: %s", errors)
    logger.info("Seed complete. Total rows upserted: %d", total_rows)


def main() -> None:
    asyncio.run(run_seed())


if __name__ == "__main__":
    main()
