"""Read-only access to the 2024 reference tables (ref_*), shaped by the rules contract models."""
import importlib
from typing import Any

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import models
from app.services.rules import contracts

# Hand-written option tables the wizard needs, by module under app/services/rules/tables/.
# TODO(#8, #9): these modules are written by the species/class-options tickets; until then they are absent.
OPTION_TABLES = ("species", "class_options", "misc")


class NotFound(Exception):
    """Unknown reference key."""


def _validate(model: type, row: Any) -> dict[str, Any]:
    return model.model_validate(row.data).model_dump()


async def list_species(session: AsyncSession) -> list[dict[str, Any]]:
    rows = (await session.scalars(select(models.RefSpecies).order_by(models.RefSpecies.name))).all()
    return [_validate(contracts.RefSpecies, r) for r in rows]


async def get_species(session: AsyncSession, key: str) -> dict[str, Any]:
    row = await session.get(models.RefSpecies, key)
    if row is None:
        raise NotFound(key)
    return _validate(contracts.RefSpecies, row)


def _official_first(sub: dict[str, Any]) -> tuple[bool, str]:
    return sub.get("source") is not None, sub["name"]


async def list_classes(session: AsyncSession) -> list[dict[str, Any]]:
    """Base classes, each with its subclasses."""
    rows = (await session.scalars(select(models.RefClass).order_by(models.RefClass.name))).all()
    subs: dict[str, list[dict[str, Any]]] = {}
    for r in rows:
        if r.subclass_of:
            subs.setdefault(r.subclass_of, []).append(_validate(contracts.RefClass, r))
    return [
        {**_validate(contracts.RefClass, r), "subclasses": sorted(subs.get(r.key, []), key=_official_first)}
        for r in rows
        if not r.subclass_of
    ]


async def get_class(session: AsyncSession, key: str) -> dict[str, Any]:
    row = await session.get(models.RefClass, key)
    if row is None:
        raise NotFound(key)
    data = _validate(contracts.RefClass, row)
    if not row.subclass_of:
        subs = (
            await session.scalars(
                select(models.RefClass).where(models.RefClass.subclass_of == key).order_by(models.RefClass.name)
            )
        ).all()
        data["subclasses"] = sorted((_validate(contracts.RefClass, s) for s in subs), key=_official_first)
    return data


async def list_backgrounds(session: AsyncSession) -> list[dict[str, Any]]:
    rows = (await session.scalars(select(models.RefBackground).order_by(models.RefBackground.name))).all()
    return [_validate(contracts.RefBackground, r) for r in rows]


async def list_feats(session: AsyncSession, type: str | None = None) -> list[dict[str, Any]]:
    rows = (await session.scalars(select(models.RefFeat).order_by(models.RefFeat.name))).all()
    feats = [_validate(contracts.RefFeat, r) for r in rows]
    return [f for f in feats if type is None or f["type"] == type]


async def _spell_rows(session: AsyncSession, class_key: str | None = None) -> list[models.RefSpell]:
    """ref_spells rows, optionally limited to a class's list (ref_class_spells)."""
    rows = (await session.scalars(select(models.RefSpell).order_by(models.RefSpell.name))).all()
    if class_key is not None:
        entry = await session.get(models.RefClassSpells, class_key)
        allowed = set(entry.spell_keys) if entry else set()
        rows = [r for r in rows if r.key in allowed]
    return list(rows)


def _by_level_name(spells: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(spells, key=lambda s: (s["level"], s["name"]))


async def list_spells(
    session: AsyncSession, class_key: str | None = None, max_level: int | None = None
) -> list[dict[str, Any]]:
    """Spells, optionally limited to a class's list (ref_class_spells) and to level <= max_level."""
    rows = await _spell_rows(session, class_key)
    spells = [contracts.spell_from_row(r.data).model_dump() for r in rows]
    return _by_level_name([s for s in spells if max_level is None or s["level"] <= max_level])


async def list_spell_details(session: AsyncSession) -> list[dict[str, Any]]:
    """Every spell with full text; rows that don't match RefSpellDetail are skipped."""
    spells: list[dict[str, Any]] = []
    for r in await _spell_rows(session):
        try:
            spells.append(contracts.RefSpellDetail.model_validate(r.data).model_dump())
        except ValidationError:
            continue
    return _by_level_name(spells)


def _item_category(data: dict[str, Any]) -> str:
    return "shield" if data.get("is_shield") else "armor"


async def list_items(session: AsyncSession, category: str | None = None) -> list[dict[str, Any]]:
    """Armor items. Category is 'armor' or 'shield' (derived from is_shield; the contract has no category field)."""
    rows = (await session.scalars(select(models.RefItem).order_by(models.RefItem.name))).all()
    armors = [a.model_dump() for a in (contracts.armor_from_row(r.data) for r in rows) if a]
    return [a for a in armors if category is None or _item_category(a) == category]


def get_options() -> dict[str, Any]:
    """Hand-written option tables (public UPPER_CASE names per module); missing modules are omitted."""
    out: dict[str, Any] = {}
    for name in OPTION_TABLES:
        try:
            mod = importlib.import_module(f"app.services.rules.tables.{name}")
        except ModuleNotFoundError as e:
            if e.name and e.name.startswith("app.services.rules.tables"):
                continue
            raise
        out[name] = {k: v for k, v in vars(mod).items() if k.isupper() and not k.startswith("_")}
    return out
