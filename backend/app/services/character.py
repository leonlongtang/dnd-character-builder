"""Character service: load reference data, preview, create, read, patch, delete."""

from typing import Any
from uuid import UUID

from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import models
from app.schemas.character import CharacterCreate
from app.services.rules import contracts as c
from app.services.rules.derive import MissingRef, Ref, derive_sheet
from app.services.rules.pending import pending_choices
from app.services.rules.validate import validate


class NotFound(Exception):
    """No such character."""


class Forbidden(Exception):
    """Caller does not own the character."""


class RulesRejected(Exception):
    """Choices break the rules; ``errors`` says where."""

    def __init__(self, errors: list[c.RuleError]):
        self.errors = errors
        super().__init__(f"{len(errors)} rule error(s)")


async def load_ref(session: AsyncSession) -> Ref:
    """Build the in-memory reference lookup the rules service works on."""
    ref = Ref()
    for table, attr, model in (
        (models.RefSpecies, "species", c.RefSpecies),
        (models.RefBackground, "backgrounds", c.RefBackground),
        (models.RefFeat, "feats", c.RefFeat),
    ):
        rows = (await session.scalars(select(table))).all()
        setattr(ref, attr, {r.key: model.model_validate(r.data) for r in rows})
    spell_rows = (await session.scalars(select(models.RefSpell))).all()
    ref.spells = {r.key: c.spell_from_row(r.data) for r in spell_rows}
    item_rows = (await session.scalars(select(models.RefItem))).all()
    ref.armor = {a.key: a for a in (c.armor_from_row(r.data) for r in item_rows) if a}
    rows = (await session.scalars(select(models.RefClass))).all()
    ref.classes = {r.key: c.RefClass.model_validate({**r.data, "subclass_of": r.subclass_of}) for r in rows}
    return ref


def _safe_sheet(choices: c.CharacterChoices, ref: Ref) -> c.Sheet | None:
    try:
        return derive_sheet(choices, ref)
    except (MissingRef, ValueError, KeyError, StopIteration):
        return None


def _promote(draft: c.DraftChoices) -> c.CharacterChoices | None:
    """Turn a draft into full choices when the required parts are there, else None."""
    try:
        return c.CharacterChoices.model_validate(draft.model_dump(exclude_none=True))
    except ValidationError:
        return None


def preview(draft: c.DraftChoices, ref: Ref) -> dict[str, Any]:
    """Validate a draft and derive what can be derived. Nothing is saved."""
    errors = validate(draft, ref)
    full = _promote(draft)
    sheet = _safe_sheet(full, ref) if full is not None and not errors else None
    return {"sheet": sheet, "errors": errors, "pending": pending_choices(draft, ref)}


def _to_choices(row: models.Character) -> c.CharacterChoices:
    return c.CharacterChoices.model_validate(
        {
            "name": row.name,
            "class_key": row.class_key,
            "subclass_key": row.subclass_key,
            "background_key": row.background_key,
            "species_key": row.species_key,
            "species_choices": row.species_choices,
            "ability_method": row.ability_method,
            "base_scores": row.base_scores,
            "background_bonus": row.background_bonus,
            "level_1_choices": row.level_1_choices,
            "levels": row.levels,
            "details": row.details,
            "hp_lost": row.hp_lost,
        }
    )


def view(row: models.Character, ref: Ref) -> dict[str, Any]:
    """Stored choices plus the derived sheet and pending choices."""
    choices = _to_choices(row)
    return {
        "id": str(row.id),
        "campaign_id": str(row.campaign_id) if row.campaign_id else None,
        "user_id": str(row.user_id) if row.user_id else None,
        "choices": choices,
        "sheet": _safe_sheet(choices, ref),
        "pending": pending_choices(choices, ref),
    }


async def create_character(session: AsyncSession, body: CharacterCreate, user_id: UUID) -> dict[str, Any]:
    campaign_id = body.campaign_id
    if campaign_id is not None and await session.get(models.Campaign, campaign_id) is None:
        raise NotFound(str(campaign_id))
    body = c.CharacterChoices.model_validate(body.model_dump(exclude={"campaign_id"}))
    ref = await load_ref(session)
    errors = validate(body, ref)
    if errors:
        raise RulesRejected(errors)
    dumped = body.model_dump(mode="json")
    row = models.Character(
        campaign_id=campaign_id,
        user_id=user_id,
        **{k: dumped[k] for k in (
            "name", "class_key", "subclass_key", "background_key", "species_key", "species_choices",
            "ability_method", "base_scores", "background_bonus", "level_1_choices", "levels", "details", "hp_lost",
        )},
    )
    session.add(row)
    await session.flush()
    return view(row, ref)


async def level_up(
    session: AsyncSession, character_id: UUID, user_id: UUID, choices: c.LevelChoices
) -> dict[str, Any]:
    """Append one level, validate the whole character, and save only if valid. Owner only."""
    row = await _get(session, character_id)
    if row.user_id != user_id:
        raise Forbidden(str(character_id))
    ref = await load_ref(session)
    current = _to_choices(row)
    if len(current.levels) >= 19:
        raise RulesRejected([c.RuleError(path="levels", code="too_many_levels", message="A character cannot go past level 20.")])
    update: dict[str, Any] = {"levels": [*current.levels, choices]}
    if choices.subclass is not None and current.subclass_key is None:
        update["subclass_key"] = choices.subclass
    updated = current.model_copy(update=update)
    errors = validate(updated, ref)
    if errors:
        raise RulesRejected(errors)
    dumped = updated.model_dump(mode="json")
    row.levels = dumped["levels"]
    row.subclass_key = dumped["subclass_key"]
    await session.flush()
    return view(row, ref)


async def list_characters(session: AsyncSession, campaign_id: UUID | None) -> list[dict[str, Any]]:
    ref = await load_ref(session)
    stmt = select(models.Character).order_by(models.Character.created_at.desc())
    if campaign_id is not None:
        stmt = stmt.where(models.Character.campaign_id == campaign_id)
    rows = (await session.scalars(stmt)).all()
    return [view(r, ref) for r in rows]


async def _get(session: AsyncSession, character_id: UUID) -> models.Character:
    row = await session.get(models.Character, character_id)
    if row is None:
        raise NotFound(str(character_id))
    return row


async def get_character(session: AsyncSession, character_id: UUID) -> dict[str, Any]:
    row = await _get(session, character_id)
    return view(row, await load_ref(session))


async def patch_character(
    session: AsyncSession,
    character_id: UUID,
    user_id: UUID,
    name: str | None,
    details: c.Details | None,
    current_hp: int | None,
) -> dict[str, Any]:
    """Change name, details and current HP only. Current HP is stored as ``hp_lost``, clamped to 0..max."""
    row = await _get(session, character_id)
    if row.user_id != user_id:
        raise Forbidden(str(character_id))
    ref = await load_ref(session)
    if name is not None:
        row.name = name
    if details is not None:
        row.details = details.model_dump(mode="json")
    if current_hp is not None:
        sheet = _safe_sheet(_to_choices(row), ref)
        if sheet is None:
            raise RulesRejected([c.RuleError(path="current_hp", code="missing_ref", message="Cannot work out max HP.")])
        row.hp_lost = sheet.max_hp - max(0, min(current_hp, sheet.max_hp))
    await session.flush()
    return view(row, ref)


async def delete_character(session: AsyncSession, character_id: UUID, user_id: UUID) -> None:
    row = await _get(session, character_id)
    if row.user_id != user_id:
        raise Forbidden(str(character_id))
    await session.delete(row)
    await session.flush()
