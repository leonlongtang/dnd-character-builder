"""Draft schemas for save/resume wizard."""

from uuid import UUID

from pydantic import BaseModel, Field


class DraftSave(BaseModel):
    """Body for saving a draft."""

    campaign_id: UUID
    draft_data: dict = Field(default_factory=dict)


class DraftResponse(BaseModel):
    """Draft in API response."""

    id: UUID
    campaign_id: UUID
    user_id: UUID
    draft_data: dict
    updated_at: str

    model_config = {"from_attributes": True}
