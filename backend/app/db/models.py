"""
SQLAlchemy models: reference tables (one per dnd5eapi.co resource) and app table (characters).

Reference tables share the same shape: index (PK), name, data (JSON).
Only the seed script writes to reference tables; the API reads from them.
"""
import uuid
from datetime import datetime, timezone
from typing import Any

from sqlalchemy import JSON, Boolean, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


# --- Reference tables (D&D SRD). Same columns for all; table name varies. ---


class DndReferenceMixin:
    """Mixin for all dnd_* tables: index (PK), name, data (full API response)."""

    index: Mapped[str] = mapped_column(String(128), primary_key=True)
    name: Mapped[str] = mapped_column(String(256), nullable=False)
    # JSON for SQLite/Postgres compatibility. Use JSONB for Postgres-only.
    data: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False)


# One table per resource (instructions: "one table per resource type").
# API resource key (e.g. "ability-scores") maps to table name dnd_ability_scores.


class DndAbilityScores(DndReferenceMixin, Base):
    __tablename__ = "dnd_ability_scores"


class DndAlignments(DndReferenceMixin, Base):
    __tablename__ = "dnd_alignments"


class DndBackgrounds(DndReferenceMixin, Base):
    __tablename__ = "dnd_backgrounds"


class DndClasses(DndReferenceMixin, Base):
    __tablename__ = "dnd_classes"


class DndConditions(DndReferenceMixin, Base):
    __tablename__ = "dnd_conditions"


class DndDamageTypes(DndReferenceMixin, Base):
    __tablename__ = "dnd_damage_types"


class DndEquipment(DndReferenceMixin, Base):
    __tablename__ = "dnd_equipment"


class DndEquipmentCategories(DndReferenceMixin, Base):
    __tablename__ = "dnd_equipment_categories"


class DndFeats(DndReferenceMixin, Base):
    __tablename__ = "dnd_feats"


class DndFeatures(DndReferenceMixin, Base):
    __tablename__ = "dnd_features"


class DndLanguages(DndReferenceMixin, Base):
    __tablename__ = "dnd_languages"


class DndMagicItems(DndReferenceMixin, Base):
    __tablename__ = "dnd_magic_items"


class DndMagicSchools(DndReferenceMixin, Base):
    __tablename__ = "dnd_magic_schools"


class DndMonsters(DndReferenceMixin, Base):
    __tablename__ = "dnd_monsters"


class DndProficiencies(DndReferenceMixin, Base):
    __tablename__ = "dnd_proficiencies"


class DndRaces(DndReferenceMixin, Base):
    __tablename__ = "dnd_races"


class DndRules(DndReferenceMixin, Base):
    __tablename__ = "dnd_rules"


class DndRuleSections(DndReferenceMixin, Base):
    __tablename__ = "dnd_rule_sections"


class DndSkills(DndReferenceMixin, Base):
    __tablename__ = "dnd_skills"


class DndSpells(DndReferenceMixin, Base):
    __tablename__ = "dnd_spells"


class DndClassSpellList(Base):
    """Spell indices available to a class. Seeded from dnd5eapi.co class spells URL."""

    __tablename__ = "dnd_class_spell_list"

    class_index: Mapped[str] = mapped_column(String(128), primary_key=True)
    spell_indices: Mapped[list[str]] = mapped_column(JSON(), nullable=False, default=list)


class DndSubclasses(DndReferenceMixin, Base):
    __tablename__ = "dnd_subclasses"


class DndSubraces(DndReferenceMixin, Base):
    __tablename__ = "dnd_subraces"


class DndTraits(DndReferenceMixin, Base):
    __tablename__ = "dnd_traits"


class DndWeaponProperties(DndReferenceMixin, Base):
    __tablename__ = "dnd_weapon_properties"


# Registry: API resource key -> model class. Used by the seed script.
RESOURCE_KEY_TO_MODEL = {
    "ability-scores": DndAbilityScores,
    "alignments": DndAlignments,
    "backgrounds": DndBackgrounds,
    "classes": DndClasses,
    "conditions": DndConditions,
    "damage-types": DndDamageTypes,
    "equipment": DndEquipment,
    "equipment-categories": DndEquipmentCategories,
    "feats": DndFeats,
    "features": DndFeatures,
    "languages": DndLanguages,
    "magic-items": DndMagicItems,
    "magic-schools": DndMagicSchools,
    "monsters": DndMonsters,
    "proficiencies": DndProficiencies,
    "races": DndRaces,
    "rules": DndRules,
    "rule-sections": DndRuleSections,
    "skills": DndSkills,
    "spells": DndSpells,
    "subclasses": DndSubclasses,
    "subraces": DndSubraces,
    "traits": DndTraits,
    "weapon-properties": DndWeaponProperties,
}


# --- App tables: users, campaigns, campaign_members, characters. ---


class User(Base):
    """User who can create campaigns (as DM), join campaigns, and create characters."""

    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    username: Mapped[str] = mapped_column(String(128), unique=True, nullable=False, index=True)
    display_name: Mapped[str | None] = mapped_column(String(256), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)

    campaigns_as_dm: Mapped[list["Campaign"]] = relationship("Campaign", back_populates="dm", foreign_keys="Campaign.dm_id")
    campaign_memberships: Mapped[list["CampaignMember"]] = relationship("CampaignMember", back_populates="user")
    characters: Mapped[list["Character"]] = relationship("Character", back_populates="user")


class Campaign(Base):
    """Campaign created by a DM. Players join via open list or by join code."""

    __tablename__ = "campaigns"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(256), nullable=False)
    dm_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    join_code: Mapped[str | None] = mapped_column(String(32), unique=True, nullable=True, index=True)
    is_open: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    status: Mapped[str] = mapped_column(String(32), default="active", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)

    dm: Mapped["User"] = relationship("User", back_populates="campaigns_as_dm", foreign_keys=[dm_id])
    members: Mapped[list["CampaignMember"]] = relationship("CampaignMember", back_populates="campaign")
    characters: Mapped[list["Character"]] = relationship("Character", back_populates="campaign")


class CampaignMember(Base):
    """User joined to a campaign (as a player). DM is also a member via campaigns.dm_id."""

    __tablename__ = "campaign_members"
    __table_args__ = (UniqueConstraint("campaign_id", "user_id", name="uq_campaign_member"),)

    campaign_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("campaigns.id", ondelete="CASCADE"), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    joined_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)

    campaign: Mapped["Campaign"] = relationship("Campaign", back_populates="members")
    user: Mapped["User"] = relationship("User", back_populates="campaign_memberships")


class Character(Base):
    """User-created character, optionally tied to a campaign and user. Created when a user joins a campaign."""

    __tablename__ = "characters"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(256), nullable=False)
    campaign_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("campaigns.id", ondelete="SET NULL"), nullable=True)
    user_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    race_index: Mapped[str] = mapped_column(String(128), nullable=False)
    subrace_index: Mapped[str | None] = mapped_column(String(128), nullable=True)
    class_index: Mapped[str] = mapped_column(String(128), nullable=False)
    subclass_index: Mapped[str | None] = mapped_column(String(128), nullable=True)
    level: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    ability_scores: Mapped[dict[str, int]] = mapped_column(JSON(), nullable=False)
    skill_proficiencies: Mapped[list[str]] = mapped_column(JSON(), nullable=False)
    starting_equipment_choices: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False)
    spells: Mapped[list[str]] = mapped_column(JSON(), nullable=False, default=list)
    current_hp: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)

    campaign: Mapped["Campaign | None"] = relationship("Campaign", back_populates="characters")
    user: Mapped["User | None"] = relationship("User", back_populates="characters")


class CharacterDraft(Base):
    """Partial wizard state for save/resume. One per (campaign_id, user_id)."""

    __tablename__ = "character_drafts"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    campaign_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("campaigns.id", ondelete="CASCADE"), nullable=False)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    draft_data: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now, onupdate=_utc_now, nullable=False)
