"""Campaign schemas."""

from uuid import UUID

from pydantic import BaseModel, Field


class CampaignCreate(BaseModel):
    """Body for creating a campaign."""

    name: str = Field(..., min_length=1, max_length=256)
    join_code: str | None = Field(None, max_length=32)
    is_open: bool = False


class CampaignJoin(BaseModel):
    """Body for joining a campaign: by code or by campaign id."""

    join_code: str | None = Field(None, max_length=32)
    campaign_id: UUID | None = None


class CampaignResponse(BaseModel):
    """Campaign in API responses."""

    id: UUID
    name: str
    dm_id: UUID
    join_code: str | None
    is_open: bool
    status: str
    created_at: str

    model_config = {"from_attributes": True}
