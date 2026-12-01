"""Initial schema for the 2024 rules: reference tables, users, campaigns, characters, drafts.

Revision ID: 001
Revises:
Create Date: 2026-12-01

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _ref_columns() -> list[sa.Column]:
    return [
        sa.Column("key", sa.String(128), nullable=False),
        sa.Column("name", sa.String(256), nullable=False),
        sa.Column("data", sa.JSON(), nullable=False),
    ]


def upgrade() -> None:
    # Reference tables (written only by the seed script)
    for table in ("ref_species", "ref_backgrounds", "ref_feats", "ref_spells", "ref_items"):
        op.create_table(table, *_ref_columns(), sa.PrimaryKeyConstraint("key"))

    op.create_table(
        "ref_classes",
        *_ref_columns(),
        sa.Column("subclass_of", sa.String(128), nullable=True),
        sa.PrimaryKeyConstraint("key"),
    )

    op.create_table(
        "ref_class_spells",
        sa.Column("class_key", sa.String(128), nullable=False),
        sa.Column("spell_keys", sa.JSON(), nullable=False),
        sa.PrimaryKeyConstraint("class_key"),
    )

    # App tables
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("username", sa.String(128), nullable=False),
        sa.Column("display_name", sa.String(256), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_users_username", "users", ["username"], unique=True)

    op.create_table(
        "campaigns",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.String(256), nullable=False),
        sa.Column("dm_id", sa.Uuid(), nullable=False),
        sa.Column("join_code", sa.String(32), nullable=True),
        sa.Column("is_open", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("status", sa.String(32), nullable=False, server_default="active"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["dm_id"], ["users.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_campaigns_join_code", "campaigns", ["join_code"], unique=True)

    op.create_table(
        "campaign_members",
        sa.Column("campaign_id", sa.Uuid(), nullable=False),
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("joined_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("campaign_id", "user_id"),
        sa.ForeignKeyConstraint(["campaign_id"], ["campaigns.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("campaign_id", "user_id", name="uq_campaign_member"),
    )

    op.create_table(
        "characters",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.String(256), nullable=False),
        sa.Column("campaign_id", sa.Uuid(), nullable=True),
        sa.Column("user_id", sa.Uuid(), nullable=True),
        sa.Column("class_key", sa.String(128), nullable=False),
        sa.Column("subclass_key", sa.String(128), nullable=True),
        sa.Column("background_key", sa.String(128), nullable=False),
        sa.Column("species_key", sa.String(128), nullable=False),
        sa.Column("species_choices", sa.JSON(), nullable=False),
        sa.Column("ability_method", sa.String(32), nullable=False),
        sa.Column("base_scores", sa.JSON(), nullable=False),
        sa.Column("background_bonus", sa.JSON(), nullable=False),
        sa.Column("level_1_choices", sa.JSON(), nullable=False),
        sa.Column("levels", sa.JSON(), nullable=False),
        sa.Column("details", sa.JSON(), nullable=False),
        sa.Column("hp_lost", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["campaign_id"], ["campaigns.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="SET NULL"),
    )

    op.create_table(
        "character_drafts",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("campaign_id", sa.Uuid(), nullable=False),
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("draft_data", sa.JSON(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["campaign_id"], ["campaigns.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
    )


def downgrade() -> None:
    # DESTRUCTIVE: drops every table, including all users, campaigns, characters and reference data.
    op.drop_table("character_drafts")
    op.drop_table("characters")
    op.drop_table("campaign_members")
    op.drop_index("ix_campaigns_join_code", table_name="campaigns")
    op.drop_table("campaigns")
    op.drop_index("ix_users_username", table_name="users")
    op.drop_table("users")
    op.drop_table("ref_class_spells")
    op.drop_table("ref_classes")
    for table in ("ref_items", "ref_spells", "ref_feats", "ref_backgrounds", "ref_species"):
        op.drop_table(table)
