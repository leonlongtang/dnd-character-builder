"""Campaign service: create, list, join, get."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Campaign, CampaignMember


async def create_campaign(
    session: AsyncSession,
    name: str,
    dm_id: UUID,
    join_code: str | None = None,
    is_open: bool = False,
) -> Campaign:
    """Create a campaign; DM is the creator. Optionally set join_code and is_open."""
    code = (join_code or "").strip() or None
    if code is not None and len(code) > 32:
        raise ValueError("join_code must be at most 32 characters")
    campaign = Campaign(
        name=name.strip(),
        dm_id=dm_id,
        join_code=code,
        is_open=is_open,
    )
    session.add(campaign)
    await session.flush()
    # DM is a member
    session.add(CampaignMember(campaign_id=campaign.id, user_id=dm_id))
    return campaign


async def list_campaigns(
    session: AsyncSession,
    open_only: bool | None = None,
) -> list[Campaign]:
    """List campaigns. If open_only=True, filter to is_open only."""
    stmt = select(Campaign).order_by(Campaign.created_at.desc())
    if open_only is True:
        stmt = stmt.where(Campaign.is_open == True)
    result = await session.execute(stmt)
    return list(result.scalars().all())


async def get_campaign(session: AsyncSession, campaign_id: UUID) -> Campaign | None:
    """Get campaign by id."""
    result = await session.execute(
        select(Campaign).where(Campaign.id == campaign_id)
    )
    return result.scalar_one_or_none()


async def join_campaign(
    session: AsyncSession,
    user_id: UUID,
    join_code: str | None = None,
    campaign_id: UUID | None = None,
) -> Campaign:
    """
    Join a campaign by join_code or campaign_id. Adds CampaignMember.
    Raises ValueError if campaign not found or not joinable.
    """
    campaign: Campaign | None = None
    if join_code:
        code = join_code.strip()
        result = await session.execute(select(Campaign).where(Campaign.join_code == code))
        campaign = result.scalar_one_or_none()
        if campaign is None:
            raise ValueError("Invalid or expired join code.")
    elif campaign_id:
        campaign = await get_campaign(session, campaign_id)
        if campaign is None:
            raise ValueError("Campaign not found.")
        if not campaign.is_open:
            raise ValueError("Campaign is not open for joining; use join code.")
    else:
        raise ValueError("Provide join_code or campaign_id.")

    existing = await session.execute(
        select(CampaignMember).where(
            CampaignMember.campaign_id == campaign.id,
            CampaignMember.user_id == user_id,
        )
    )
    if existing.scalar_one_or_none() is not None:
        return campaign  # already a member

    session.add(CampaignMember(campaign_id=campaign.id, user_id=user_id))
    await session.flush()
    return campaign
