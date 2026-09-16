"""Draft service: save, get, delete. One draft per (campaign_id, user_id)."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import CharacterDraft


async def save_draft(
    session: AsyncSession,
    campaign_id: UUID,
    user_id: UUID,
    draft_data: dict,
) -> CharacterDraft:
    """Upsert draft for (campaign_id, user_id). Returns the draft."""
    result = await session.execute(
        select(CharacterDraft).where(
            CharacterDraft.campaign_id == campaign_id,
            CharacterDraft.user_id == user_id,
        )
    )
    draft = result.scalar_one_or_none()
    if draft is not None:
        draft.draft_data = draft_data
        await session.flush()
        return draft
    draft = CharacterDraft(
        campaign_id=campaign_id,
        user_id=user_id,
        draft_data=draft_data,
    )
    session.add(draft)
    await session.flush()
    return draft


async def get_draft(
    session: AsyncSession,
    campaign_id: UUID,
    user_id: UUID,
) -> CharacterDraft | None:
    """Get draft for (campaign_id, user_id), or None."""
    result = await session.execute(
        select(CharacterDraft).where(
            CharacterDraft.campaign_id == campaign_id,
            CharacterDraft.user_id == user_id,
        )
    )
    return result.scalar_one_or_none()


async def delete_draft(
    session: AsyncSession,
    campaign_id: UUID,
    user_id: UUID,
) -> bool:
    """Delete draft for (campaign_id, user_id). Returns True if deleted."""
    result = await session.execute(
        select(CharacterDraft).where(
            CharacterDraft.campaign_id == campaign_id,
            CharacterDraft.user_id == user_id,
        )
    )
    draft = result.scalar_one_or_none()
    if draft is None:
        return False
    await session.delete(draft)
    await session.flush()
    return True
