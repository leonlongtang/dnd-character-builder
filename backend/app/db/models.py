"""
SQLAlchemy models: reference tables (2024 rules, Open5e v2) and app tables.

Reference tables share the same shape: key (PK), name, data (JSON).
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


# --- Reference tables (D&D 2024 SRD via Open5e v2). Same columns for all; table name varies. ---


class RefMixin:
    """Mixin for ref_* tables: key (PK), name, data (parsed contract model as JSON)."""

    key: Mapped[str] = mapped_column(String(128), primary_key=True)
    name: Mapped[str] = mapped_column(String(256), nullable=False)
    data: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False)


class RefSpecies(RefMixin, Base):
    __tablename__ = "ref_species"


class RefClass(RefMixin, Base):
    """Base classes and subclasses. subclass_of is the parent class key for subclasses."""

    __tablename__ = "ref_classes"

    subclass_of: Mapped[str | None] = mapped_column(String(128), nullable=True)


class RefBackground(RefMixin, Base):
    __tablename__ = "ref_backgrounds"


class RefFeat(RefMixin, Base):
    __tablename__ = "ref_feats"


class RefSpell(RefMixin, Base):
    __tablename__ = "ref_spells"


class RefItem(RefMixin, Base):
    __tablename__ = "ref_items"


class RefClassSpells(Base):
    """Spell keys available to a class. Derived from ref_spells by the seed."""

    __tablename__ = "ref_class_spells"

    class_key: Mapped[str] = mapped_column(String(128), primary_key=True)
    spell_keys: Mapped[list[str]] = mapped_column(JSON(), nullable=False, default=list)


# --- App tables: users, campaigns, campaign_members, characters, character_drafts. ---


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
    """Stored character choices. Stats are derived by the rules service; level = 1 + len(levels)."""

    __tablename__ = "characters"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(256), nullable=False)
    campaign_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("campaigns.id", ondelete="SET NULL"), nullable=True)
    user_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    class_key: Mapped[str] = mapped_column(String(128), nullable=False)
    subclass_key: Mapped[str | None] = mapped_column(String(128), nullable=True)
    background_key: Mapped[str] = mapped_column(String(128), nullable=False)
    species_key: Mapped[str] = mapped_column(String(128), nullable=False)
    species_choices: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False, default=dict)
    ability_method: Mapped[str] = mapped_column(String(32), nullable=False)
    base_scores: Mapped[dict[str, int]] = mapped_column(JSON(), nullable=False)
    background_bonus: Mapped[dict[str, int]] = mapped_column(JSON(), nullable=False, default=dict)
    level_1_choices: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False, default=dict)
    levels: Mapped[list[dict[str, Any]]] = mapped_column(JSON(), nullable=False, default=list)
    details: Mapped[dict[str, Any]] = mapped_column(JSON(), nullable=False, default=dict)
    # Current HP = max HP - hp_lost, so level-ups and CON changes never leave HP stale.
    hp_lost: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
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
