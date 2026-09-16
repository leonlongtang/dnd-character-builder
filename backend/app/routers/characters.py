"""Characters router: list, create, get, draft (save/resume). Scoped by campaign_id / user_id."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_async_session
from app.deps import get_current_user_id
from app.schemas.character import CharacterCreate, CharacterUpdate
from app.schemas.draft import DraftSave
from app.services.character import (
    create_character as svc_create_character,
    delete_character as svc_delete_character,
    get_character as svc_get_character,
    list_characters as svc_list_characters,
    update_character as svc_update_character,
)
from app.services.draft import delete_draft as svc_delete_draft, get_draft as svc_get_draft, save_draft as svc_save_draft
from app.services.validation import validate_character

router = APIRouter(prefix="/characters", tags=["characters"])


def _ensure_owner(character, current_user_id: UUID) -> None:
    """Raise 403 if character is not owned by current user."""
    if character.user_id is None or character.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this character.")


def _character_to_data(c):
    return {
        "id": str(c.id),
        "name": c.name,
        "campaign_id": str(c.campaign_id) if c.campaign_id else None,
        "user_id": str(c.user_id) if c.user_id else None,
        "race_index": c.race_index,
        "subrace_index": c.subrace_index,
        "class_index": c.class_index,
        "subclass_index": c.subclass_index,
        "level": c.level,
        "ability_scores": c.ability_scores,
        "skill_proficiencies": c.skill_proficiencies,
        "starting_equipment_choices": c.starting_equipment_choices,
        "spells": getattr(c, "spells", None) or [],
        "current_hp": getattr(c, "current_hp", None),
        "created_at": c.created_at.isoformat(),
    }


@router.get("")
async def list_characters(
    campaign_id: UUID | None = None,
    user_id: UUID | None = None,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """
    List characters. Filter by campaign_id and/or user_id.
    When only current user's characters are needed, use X-User-Id (applied as user_id filter).
    """
    # If no filters, default to current user's characters
    uid = user_id if user_id is not None else current_user_id
    characters = await svc_list_characters(session, campaign_id=campaign_id, user_id=uid)
    return {"success": True, "data": [_character_to_data(c) for c in characters]}


@router.post("", status_code=201)
async def create_character(
    body: CharacterCreate,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Create a character. Validates payload; returns 400 with validation errors if invalid."""
    payload = body.model_dump()
    if payload.get("user_id") is None:
        payload["user_id"] = current_user_id
    # Convert UUIDs to strings for validation (validation expects dict with primitive types)
    payload_for_validation = {k: (str(v) if isinstance(v, UUID) else v) for k, v in payload.items()}
    errors = validate_character(payload_for_validation)
    if errors:
        raise HTTPException(status_code=400, detail={"message": "Validation failed", "errors": errors})
    character = await svc_create_character(session, payload)
    return {"success": True, "data": _character_to_data(character)}


# --- Draft (must be before /{character_id}) ---


@router.post("/draft")
async def save_draft(
    body: DraftSave,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Save wizard state as draft. One draft per (campaign_id, user_id); overwrites existing."""
    draft = await svc_save_draft(session, body.campaign_id, current_user_id, body.draft_data)
    return {
        "success": True,
        "data": {
            "id": str(draft.id),
            "campaign_id": str(draft.campaign_id),
            "user_id": str(draft.user_id),
            "draft_data": draft.draft_data,
            "updated_at": draft.updated_at.isoformat(),
        },
    }


@router.get("/draft")
async def get_draft(
    campaign_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Get draft for resume. 404 if none."""
    draft = await svc_get_draft(session, campaign_id, current_user_id)
    if draft is None:
        raise HTTPException(status_code=404, detail="No draft found.")
    return {
        "success": True,
        "data": {
            "id": str(draft.id),
            "campaign_id": str(draft.campaign_id),
            "user_id": str(draft.user_id),
            "draft_data": draft.draft_data,
            "updated_at": draft.updated_at.isoformat(),
        },
    }


@router.delete("/draft")
async def delete_draft(
    campaign_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Delete draft (e.g. after finalize)."""
    deleted = await svc_delete_draft(session, campaign_id, current_user_id)
    return {"success": True, "data": {"deleted": deleted}}


@router.get("/{character_id}")
async def get_character(
    character_id: UUID,
    session: AsyncSession = Depends(get_async_session),
) -> dict:
    """Get character by id."""
    character = await svc_get_character(session, character_id)
    if character is None:
        raise HTTPException(status_code=404, detail="Character not found.")
    return {"success": True, "data": _character_to_data(character)}


@router.patch("/{character_id}")
async def update_character(
    character_id: UUID,
    body: CharacterUpdate,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Update character (partial). Only the owner can update. Validates merged payload."""
    character = await svc_get_character(session, character_id)
    if character is None:
        raise HTTPException(status_code=404, detail="Character not found.")
    _ensure_owner(character, current_user_id)
    payload = body.model_dump(exclude_unset=True)
    if not payload:
        return {"success": True, "data": _character_to_data(character)}
    try:
        updated = await svc_update_character(session, character_id, current_user_id, payload)
    except ValueError as e:
        errors = e.args[0] if e.args and isinstance(e.args[0], list) else [str(e)]
        raise HTTPException(status_code=400, detail={"message": "Validation failed", "errors": errors})
    if updated is None:
        raise HTTPException(status_code=403, detail="Not authorized to modify this character.")
    await session.commit()
    await session.refresh(updated)
    return {"success": True, "data": _character_to_data(updated)}


@router.delete("/{character_id}", status_code=204)
async def delete_character(
    character_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    current_user_id: UUID = Depends(get_current_user_id),
) -> None:
    """Delete character. Only the owner can delete."""
    deleted = await svc_delete_character(session, character_id, current_user_id)
    if not deleted:
        character = await svc_get_character(session, character_id)
        if character is None:
            raise HTTPException(status_code=404, detail="Character not found.")
        raise HTTPException(status_code=403, detail="Not authorized to delete this character.")
    await session.commit()
