"""Characters router: preview, create, list, get, patch, delete, drafts."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_async_session
from app.deps import get_current_user_id
from app.schemas.character import CharacterCreate, CharacterPatch
from app.services import character as svc
from app.services import draft as draft_svc
from app.services import equipment as equipment_svc
from app.services import spells as spells_svc
from app.services.rules.contracts import DraftChoices, LevelChoices

router = APIRouter(prefix="/characters", tags=["characters"])


def _ok(data) -> dict:
    return {"success": True, "data": data}


def _http(e: Exception) -> HTTPException:
    if isinstance(e, svc.RulesRejected):
        return HTTPException(400, detail={"errors": [x.model_dump() for x in e.errors]})
    if isinstance(e, svc.Forbidden):
        return HTTPException(403, detail="Only the character's owner can do that.")
    return HTTPException(404, detail="Not found.")


@router.post("/preview")
async def preview_character(body: DraftChoices, session: AsyncSession = Depends(get_async_session)) -> dict:
    """Validate and derive a draft without saving. Returns {sheet, errors, pending}."""
    return _ok(svc.preview(body, await svc.load_ref(session)))


# Draft routes come before /{character_id} so "draft" is never read as an id.
@router.post("/draft")
async def save_draft(
    body: DraftChoices,
    campaign_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    try:
        saved = await draft_svc.save_draft(session, campaign_id, user_id, body)
    except draft_svc.CampaignNotFound as e:
        raise _http(e) from e
    return _ok(saved)


@router.get("/draft")
async def get_draft(
    campaign_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    draft = await draft_svc.get_draft(session, campaign_id, user_id)
    if draft is None:
        raise HTTPException(404, detail="No draft.")
    return _ok(draft)


@router.delete("/draft")
async def delete_draft(
    campaign_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    if not await draft_svc.delete_draft(session, campaign_id, user_id):
        raise HTTPException(404, detail="No draft.")
    return _ok(None)


@router.post("", status_code=201)
async def create_character(
    body: CharacterCreate,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Validate through the rules service. 400 {errors: RuleError[]} or 201 with the character."""
    try:
        return _ok(await svc.create_character(session, body, user_id))
    except (svc.RulesRejected, svc.NotFound) as e:
        raise _http(e) from e


@router.get("")
async def list_characters(campaign_id: UUID | None = None, session: AsyncSession = Depends(get_async_session)) -> dict:
    return _ok(await svc.list_characters(session, campaign_id))


@router.get("/{character_id}")
async def get_character(character_id: UUID, session: AsyncSession = Depends(get_async_session)) -> dict:
    try:
        return _ok(await svc.get_character(session, character_id))
    except svc.NotFound as e:
        raise _http(e) from e


@router.get("/{character_id}/equipment")
async def get_equipment(character_id: UUID, session: AsyncSession = Depends(get_async_session)) -> dict:
    try:
        return _ok(await equipment_svc.get_equipment(session, character_id))
    except svc.NotFound as e:
        raise _http(e) from e


@router.get("/{character_id}/spells")
async def get_spells(character_id: UUID, session: AsyncSession = Depends(get_async_session)) -> dict:
    try:
        return _ok(await spells_svc.get_spells(session, character_id))
    except svc.NotFound as e:
        raise _http(e) from e


@router.patch("/{character_id}")
async def patch_character(
    character_id: UUID,
    body: CharacterPatch,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    try:
        data = await svc.patch_character(session, character_id, user_id, body.name, body.details, body.current_hp)
    except (svc.NotFound, svc.Forbidden, svc.RulesRejected) as e:
        raise _http(e) from e
    return _ok(data)


@router.post("/{character_id}/level-up")
async def level_up_character(
    character_id: UUID,
    body: LevelChoices,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Append one level. 400 {errors: RuleError[]} when invalid (nothing saved), 403 unless owner."""
    try:
        data = await svc.level_up(session, character_id, user_id, body)
    except (svc.NotFound, svc.Forbidden, svc.RulesRejected) as e:
        raise _http(e) from e
    return _ok(data)


@router.delete("/{character_id}")
async def delete_character(
    character_id: UUID,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    try:
        await svc.delete_character(session, character_id, user_id)
    except (svc.NotFound, svc.Forbidden) as e:
        raise _http(e) from e
    return _ok(None)
