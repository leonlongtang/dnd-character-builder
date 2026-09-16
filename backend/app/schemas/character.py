"""Character schemas."""

from uuid import UUID

from pydantic import BaseModel, Field


class CharacterCreate(BaseModel):
    """Body for creating a character (wizard finalize)."""

    name: str = Field(..., min_length=1, max_length=256)
    campaign_id: UUID | None = None
    user_id: UUID | None = None
    race_index: str = Field(..., max_length=128)
    subrace_index: str | None = Field(None, max_length=128)
    class_index: str = Field(..., max_length=128)
    subclass_index: str | None = Field(None, max_length=128)
    level: int = Field(1, ge=1)
    ability_scores: dict[str, int] = Field(...)
    skill_proficiencies: list[str] = Field(...)
    starting_equipment_choices: dict = Field(default_factory=dict)
    spells: list[str] = Field(default_factory=list)
    current_hp: int | None = None


class CharacterUpdate(BaseModel):
    """Body for PATCH: partial update. Only provided fields are updated."""

    name: str | None = Field(None, min_length=1, max_length=256)
    race_index: str | None = Field(None, max_length=128)
    subrace_index: str | None = None
    class_index: str | None = Field(None, max_length=128)
    subclass_index: str | None = None
    level: int | None = Field(None, ge=1)
    ability_scores: dict[str, int] | None = None
    skill_proficiencies: list[str] | None = None
    starting_equipment_choices: dict | None = None
    spells: list[str] | None = None
    current_hp: int | None = None


class CharacterResponse(BaseModel):
    """Character in API responses."""

    id: UUID
    name: str
    campaign_id: UUID | None
    user_id: UUID | None
    race_index: str
    subrace_index: str | None
    class_index: str
    subclass_index: str | None
    level: int
    created_at: str

    model_config = {"from_attributes": True}
