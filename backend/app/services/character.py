"""Character service: create, list, get, update, delete."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Character
from app.services.validation import validate_character


def _character_to_dict(c: Character) -> dict:
    """Map character to payload-like dict for validation merge."""
    return {
        "name": c.name,
        "race_index": c.race_index,
        "subrace_index": c.subrace_index,
        "class_index": c.class_index,
        "subclass_index": c.subclass_index,
        "level": c.level,
        "ability_scores": c.ability_scores,
        "skill_proficiencies": c.skill_proficiencies,
        "starting_equipment_choices": c.starting_equipment_choices or {},
        "spells": getattr(c, "spells", None) or [],
        "current_hp": getattr(c, "current_hp", None),
    }


async def create_character(session: AsyncSession, payload: dict) -> Character:
    """Create a character from validated payload. Caller ensures campaign_id/user_id if required."""
    character = Character(
        name=payload["name"],
        campaign_id=payload.get("campaign_id"),
        user_id=payload.get("user_id"),
        race_index=payload["race_index"],
        subrace_index=payload.get("subrace_index"),
        class_index=payload["class_index"],
        subclass_index=payload.get("subclass_index"),
        level=payload.get("level", 1),
        ability_scores=payload["ability_scores"],
        skill_proficiencies=payload["skill_proficiencies"],
        starting_equipment_choices=payload.get("starting_equipment_choices", {}),
        spells=payload.get("spells", []),
    )
    session.add(character)
    await session.flush()
    return character


async def list_characters(
    session: AsyncSession,
    campaign_id: UUID | None = None,
    user_id: UUID | None = None,
) -> list[Character]:
    """List characters, optionally filtered by campaign_id and/or user_id."""
    stmt = select(Character).order_by(Character.created_at.desc())
    if campaign_id is not None:
        stmt = stmt.where(Character.campaign_id == campaign_id)
    if user_id is not None:
        stmt = stmt.where(Character.user_id == user_id)
    result = await session.execute(stmt)
    return list(result.scalars().all())


async def get_character(session: AsyncSession, character_id: UUID) -> Character | None:
    """Get character by id."""
    result = await session.execute(select(Character).where(Character.id == character_id))
    return result.scalar_one_or_none()


async def update_character(
    session: AsyncSession,
    character_id: UUID,
    current_user_id: UUID,
    payload: dict,
) -> Character | None:
    """
    Update character by id. Only the owner (user_id match) can update.
    Payload contains only fields to update; merged with existing for validation.
    Returns updated character or None if not found / not owner.
    Raises ValueError(errors) if merged payload fails validation.
    """
    character = await get_character(session, character_id)
    if character is None:
        return None
    if character.user_id != current_user_id:
        return None
    merged = {**_character_to_dict(character), **{k: v for k, v in payload.items() if v is not None}}
    merged["campaign_id"] = str(character.campaign_id) if character.campaign_id else None
    merged["user_id"] = str(character.user_id) if character.user_id else None
    errors = validate_character(merged)
    if errors:
        raise ValueError(errors)
    if "name" in payload and payload["name"] is not None:
        character.name = payload["name"]
    if "race_index" in payload and payload["race_index"] is not None:
        character.race_index = payload["race_index"]
    if "subrace_index" in payload:
        character.subrace_index = payload["subrace_index"]
    if "class_index" in payload and payload["class_index"] is not None:
        character.class_index = payload["class_index"]
    if "subclass_index" in payload:
        character.subclass_index = payload["subclass_index"]
    if "level" in payload and payload["level"] is not None:
        character.level = payload["level"]
    if "ability_scores" in payload and payload["ability_scores"] is not None:
        character.ability_scores = payload["ability_scores"]
    if "skill_proficiencies" in payload and payload["skill_proficiencies"] is not None:
        character.skill_proficiencies = payload["skill_proficiencies"]
    if "starting_equipment_choices" in payload and payload["starting_equipment_choices"] is not None:
        character.starting_equipment_choices = payload["starting_equipment_choices"]
    if "spells" in payload and payload["spells"] is not None:
        character.spells = payload["spells"]
    if "current_hp" in payload:
        character.current_hp = payload["current_hp"]
    await session.flush()
    return character


async def delete_character(
    session: AsyncSession,
    character_id: UUID,
    current_user_id: UUID,
) -> bool:
    """Delete character by id. Only the owner can delete. Returns True if deleted."""
    character = await get_character(session, character_id)
    if character is None or character.user_id != current_user_id:
        return False
    await session.delete(character)
    await session.flush()
    return True
