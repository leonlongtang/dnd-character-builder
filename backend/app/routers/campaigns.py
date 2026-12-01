"""Campaigns router: create, list, join, get."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_async_session
from app.deps import get_current_user_id
from app.schemas.campaign import CampaignCreate, CampaignJoin
from app.services.campaign import (
    create_campaign as svc_create_campaign,
    get_campaign,
    join_campaign as svc_join_campaign,
    list_campaigns as svc_list_campaigns,
)

router = APIRouter(prefix="/campaigns", tags=["campaigns"])


def _campaign_to_data(c):
    return {
        "id": str(c.id),
        "name": c.name,
        "dm_id": str(c.dm_id),
        "join_code": c.join_code,
        "is_open": c.is_open,
        "status": c.status,
        "created_at": c.created_at.isoformat(),
    }


@router.post("", status_code=201)
async def create_campaign(
    body: CampaignCreate,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Create a campaign. DM is the current user (X-User-Id)."""
    try:
        campaign = await svc_create_campaign(
            session, body.name, user_id, body.join_code, body.is_open
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    return {"success": True, "data": _campaign_to_data(campaign)}


@router.get("")
async def list_campaigns(
    open: bool | None = None,
    session: AsyncSession = Depends(get_async_session),
) -> dict:
    """List campaigns. ?open=true for open-only (join list)."""
    campaigns = await svc_list_campaigns(session, open_only=open)
    return {"success": True, "data": [_campaign_to_data(c) for c in campaigns]}


@router.post("/join")
async def join_campaign(
    body: CampaignJoin,
    session: AsyncSession = Depends(get_async_session),
    user_id: UUID = Depends(get_current_user_id),
) -> dict:
    """Join a campaign by join_code or campaign_id (if campaign is open)."""
    try:
        campaign = await svc_join_campaign(
            session, user_id, join_code=body.join_code, campaign_id=body.campaign_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    return {"success": True, "data": _campaign_to_data(campaign)}


@router.get("/{campaign_id}")
async def get_campaign_by_id(
    campaign_id: UUID,
    session: AsyncSession = Depends(get_async_session),
) -> dict:
    """Get campaign by id (for lobby)."""
    campaign = await get_campaign(session, campaign_id)
    if campaign is None:
        raise HTTPException(status_code=404, detail="Campaign not found.")
    return {"success": True, "data": _campaign_to_data(campaign)}
