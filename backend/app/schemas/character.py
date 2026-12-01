"""Character API schemas. Choice shapes live in app.services.rules.contracts."""

from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.services.rules.contracts import CharacterChoices, Details


class CharacterCreate(CharacterChoices):
    """Body for POST /characters: the stored choices plus the campaign."""

    campaign_id: UUID | None = None


class CharacterPatch(BaseModel):
    """Body for PATCH /characters/{id}. Only these fields can change; rule choices cannot."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: str | None = Field(default=None, min_length=1, max_length=256)
    details: Details | None = None
    current_hp: int | None = None
