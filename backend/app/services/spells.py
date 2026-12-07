"""Spells of a saved character: class, Magic Initiate and species sources merged by key."""

from uuid import UUID

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import models
from app.services import character as char_svc
from app.services.rules import contracts as c
from app.services.rules.derive import (
    MissingRef,
    class_spell_keys,
    derive_sheet,
    magic_initiate_spell_keys,
    species_spell_keys,
)
from app.services.rules.tables.species import SPECIES_OPTIONS


async def _spells(session: AsyncSession, keys: set[str]) -> dict[str, c.RefSpellDetail]:
    if not keys:
        return {}
    rows = (await session.scalars(select(models.RefSpell).where(models.RefSpell.key.in_(keys)))).all()
    out: dict[str, c.RefSpellDetail] = {}
    for r in rows:
        try:
            out[r.key] = c.RefSpellDetail.model_validate(r.data)
        except ValidationError:  # a row that doesn't match the contract: leave the reference fields null
            continue
    return out


def _species_names(species_name: str, character: c.CharacterChoices) -> dict[str, str]:
    """Spell name by key for the character's species option, when the table can tell."""
    if species_name not in SPECIES_OPTIONS:
        return {}
    field_, options = SPECIES_OPTIONS[species_name]
    opt = options.get(getattr(character.species_choices, field_) or "")
    if opt is None:
        return {}
    return {k: k.removeprefix("srd-2024_").replace("-", " ").title() for k, _ in opt.spell_keys}


async def get_spells(session: AsyncSession, character_id: UUID) -> c.SpellsPage:
    row = await char_svc._get(session, character_id)
    character = char_svc._to_choices(row)
    ref = await char_svc.load_ref(session)
    species = ref.species.get(character.species_key)
    species_name = species.name if species else ""
    try:
        sheet = derive_sheet(character, ref)
    except (MissingRef, ValueError, KeyError, StopIteration):
        sheet = None
    level = 1 + len(character.levels)

    cantrips, prepared, book = class_spell_keys(character)
    # key -> (sources, prepared); dicts keep first-seen order
    merged: dict[str, tuple[list[c.SpellSource], bool]] = {}

    def add(key: str, source: c.SpellSource, is_prepared: bool) -> None:
        sources, was = merged.get(key, ([], False))
        if source not in sources:
            sources.append(source)
        merged[key] = (sources, was or is_prepared)

    for key in (*cantrips, *prepared):
        add(key, "class", True)
    for key in book:
        add(key, "class", key in prepared)
    for key in magic_initiate_spell_keys(character):
        add(key, "magic_initiate", True)
    for key in species_spell_keys(species_name, character, level):
        add(key, "species", True)

    details = await _spells(session, set(merged))
    names = _species_names(species_name, character)
    spells: list[c.SpellEntry] = []
    for key, (sources, is_prepared) in merged.items():
        detail = details.get(key)
        fields = detail.model_dump(exclude={"class_keys"}) if detail else {"name": names.get(key)}
        spells.append(c.SpellEntry(**{**fields, "key": key, "sources": sources, "prepared": is_prepared}))
    spells.sort(key=lambda s: (s.level if s.level is not None else 99, s.name or s.key))
    return c.SpellsPage(
        spellcasting=sheet.spellcasting if sheet else None,
        slots=list(sheet.spell_slots) if sheet else [],
        spells=spells,
    )
