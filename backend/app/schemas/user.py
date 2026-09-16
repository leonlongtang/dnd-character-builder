"""User schemas. Username-only identity: no password."""

from uuid import UUID

from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    """Body for get-or-create user by username."""

    username: str = Field(..., min_length=1, max_length=128)


class UserResponse(BaseModel):
    """User in API responses."""

    id: UUID
    username: str
    display_name: str | None
    created_at: str

    model_config = {"from_attributes": True}
