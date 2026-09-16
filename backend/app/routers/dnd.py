"""
D&D reference data router. Read-only: list and detail endpoints from DB.
All responses use envelope: { "success": true, "data": ... }.
"""
import json
import logging
from typing import Any

from fastapi import APIRouter, Depends, HTTPException

logger = logging.getLogger(__name__)
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_async_session
from app.db.models import (
    DndAbilityScores,
    DndBackgrounds,
    DndClassSpellList,
    DndClasses,
    DndRaces,
    DndSkills,
    DndSpells,
    DndSubclasses,
    DndSubraces,
)

router = APIRouter(tags=["dnd"])


def _list_response(items: list[dict[str, Any]]) -> dict[str, Any]:
    return {"success": True, "data": items}


def _detail_response(data: dict[str, Any]) -> dict[str, Any]:
    return {"success": True, "data": data}


async def _list_resource(
    session: AsyncSession,
    model_class: type,
) -> dict[str, Any]:
    stmt = select(model_class).order_by(model_class.name)
    result = await session.execute(stmt)
    rows = result.scalars().all()
    return _list_response([{"index": r.index, "name": r.name} for r in rows])


async def _detail_resource(
    session: AsyncSession,
    model_class: type,
    index: str,
) -> dict[str, Any]:
    stmt = select(model_class).where(model_class.index == index)
    result = await session.execute(stmt)
    row = result.scalar_one_or_none()
    if row is None:
        raise HTTPException(status_code=404, detail=f"Not found: {index}")
    return _detail_response(row.data)


# --- List endpoints ---


@router.get("/classes")
async def list_classes(session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _list_resource(session, DndClasses)


@router.get("/races")
async def list_races(session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _list_resource(session, DndRaces)


@router.get("/skills")
async def list_skills(session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _list_resource(session, DndSkills)


@router.get("/ability-scores")
async def list_ability_scores(session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _list_resource(session, DndAbilityScores)


@router.get("/backgrounds")
async def list_backgrounds(session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _list_resource(session, DndBackgrounds)


@router.get("/spells")
async def list_spells(session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    """List spells with index, name, and level (0 = cantrip) for wizard spell picker."""
    stmt = select(DndSpells).order_by(DndSpells.name)
    result = await session.execute(stmt)
    rows = result.scalars().all()
    items = [
        {"index": r.index, "name": r.name, "level": r.data.get("level", 0) if isinstance(r.data, dict) else 0}
        for r in rows
    ]
    return _list_response(items)


# --- Detail endpoints ---


@router.get("/classes/{index}")
async def get_class(index: str, session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    """Return class detail (e.g. hit_die) from seeded dnd_classes."""
    return await _detail_resource(session, DndClasses, index)


# How to check what this endpoint returns every time:
# 1. Backend terminal: each request is logged, e.g. "GET /dnd/classes/wizard/spells -> row_exists=True, count=...".
# 2. Browser: DevTools (F12) → Network → filter by "spells" or "Fetch/XHR" → click the request to
#    /dnd/classes/<class>/spells → Response tab shows {"success": true, "data": [...]}.
# 3. Command line: curl http://localhost:8000/dnd/classes/wizard/spells
# If you see count=0 or data:[], run the seed so class spell lists are populated: python -m app.dnd_seed.run


def _normalize_spell_indices(raw: Any) -> list[str]:
    """Ensure we return a list of strings. SQLite JSON columns can come back as a string."""
    if raw is None:
        return []
    if isinstance(raw, list):
        return [x for x in raw if isinstance(x, str)]
    if isinstance(raw, str):
        try:
            parsed = json.loads(raw)
            return [x for x in parsed if isinstance(x, str)] if isinstance(parsed, list) else []
        except (json.JSONDecodeError, TypeError):
            return []
    return []


@router.get("/classes/{index}/spells")
async def list_class_spells(
    index: str,
    session: AsyncSession = Depends(get_async_session),
) -> dict[str, Any]:
    """List spell indices available to this class. Returns empty list if class has no spell list."""
    stmt = select(DndClassSpellList).where(DndClassSpellList.class_index == index)
    result = await session.execute(stmt)
    row = result.scalar_one_or_none()
    indices: list[str] = _normalize_spell_indices(row.spell_indices) if row else []
    # Log so you can see in the backend terminal what is returned every time
    logger.info("GET /dnd/classes/%s/spells -> row_exists=%s, count=%d", index, row is not None, len(indices))
    return {"success": True, "data": indices}


@router.get("/races/{index}")
async def get_race(index: str, session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _detail_resource(session, DndRaces, index)


@router.get("/subclasses/{index}")
async def get_subclass(index: str, session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _detail_resource(session, DndSubclasses, index)


@router.get("/subraces/{index}")
async def get_subrace(index: str, session: AsyncSession = Depends(get_async_session)) -> dict[str, Any]:
    return await _detail_resource(session, DndSubraces, index)
