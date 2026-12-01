"""Draft service: one wizard draft per (campaign, user)."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Campaign, CharacterDraft
from app.services.rules.contracts import DraftChoices


class CampaignNotFound(Exception):
    """No such campaign."""


async def _find(session: AsyncSession, campaign_id: UUID, user_id: UUID) -> CharacterDraft | None:
    return (
        await session.scalars(
            select(CharacterDraft).where(
                CharacterDraft.campaign_id == campaign_id, CharacterDraft.user_id == user_id
            )
        )
    ).first()


async def save_draft(session: AsyncSession, campaign_id: UUID, user_id: UUID, draft: DraftChoices) -> DraftChoices:
    """Create or replace the caller's draft for the campaign."""
    if await session.get(Campaign, campaign_id) is None:
        raise CampaignNotFound(str(campaign_id))
    data = draft.model_dump(mode="json", exclude_none=True)
    row = await _find(session, campaign_id, user_id)
    if row is None:
        session.add(CharacterDraft(campaign_id=campaign_id, user_id=user_id, draft_data=data))
    else:
        row.draft_data = data
    await session.flush()
    return draft


async def get_draft(session: AsyncSession, campaign_id: UUID, user_id: UUID) -> DraftChoices | None:
    row = await _find(session, campaign_id, user_id)
    return DraftChoices.model_validate(row.draft_data) if row else None


async def delete_draft(session: AsyncSession, campaign_id: UUID, user_id: UUID) -> bool:
    row = await _find(session, campaign_id, user_id)
    if row is None:
        return False
    await session.delete(row)
    await session.flush()
    return True
