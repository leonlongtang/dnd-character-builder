"""D&D 2024 reference data router. Thin: parse, call services.reference, return."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_async_session
from app.services import reference
from app.services.rules.contracts import FeatType

router = APIRouter(tags=["dnd"])


def _ok(data):
    return {"success": True, "data": data}


async def _one(fn, session, key: str):
    try:
        return _ok(await fn(session, key))
    except reference.NotFound:
        raise HTTPException(status_code=404, detail=f"Unknown key: {key}") from None


@router.get("/species")
async def species(session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await reference.list_species(session))


@router.get("/species/{key}")
async def species_detail(key: str, session: AsyncSession = Depends(get_async_session)) -> dict:
    return await _one(reference.get_species, session, key)


@router.get("/classes")
async def classes(session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await reference.list_classes(session))


@router.get("/classes/{key}")
async def class_detail(key: str, session: AsyncSession = Depends(get_async_session)) -> dict:
    return await _one(reference.get_class, session, key)


@router.get("/backgrounds")
async def backgrounds(session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await reference.list_backgrounds(session))


@router.get("/feats")
async def feats(type: FeatType | None = None, session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await reference.list_feats(session, type))


@router.get("/spells")
async def spells(
    class_key: str | None = None,
    max_level: int | None = None,
    session: AsyncSession = Depends(get_async_session),
) -> dict:
    return _ok(await reference.list_spells(session, class_key, max_level))


# Declared as a literal path; there is no /spells/{key} route to clash with.
@router.get("/spells/details")
async def spell_details(session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await reference.list_spell_details(session))


@router.get("/items")
async def items(category: str | None = None, session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await reference.list_items(session, category))


@router.get("/options")
async def options() -> dict:
    return _ok(reference.get_options())
