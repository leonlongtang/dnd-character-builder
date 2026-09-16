"""Add users, campaigns, campaign_members; link characters to campaign and user.

Revision ID: 002
Revises: 001
Create Date: 2025-02-14

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "002"
down_revision: Union[str, None] = "001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # users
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

    # campaigns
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

    # campaign_members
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

    # characters: add campaign_id and user_id (nullable for existing rows)
    # SQLite does not support ALTER ADD CONSTRAINT; use batch mode (copy-and-move).
    with op.batch_alter_table("characters") as batch_op:
        batch_op.add_column(sa.Column("campaign_id", sa.Uuid(), nullable=True))
        batch_op.add_column(sa.Column("user_id", sa.Uuid(), nullable=True))
        batch_op.create_foreign_key(
            "fk_characters_campaign_id",
            "campaigns",
            ["campaign_id"],
            ["id"],
            ondelete="SET NULL",
        )
        batch_op.create_foreign_key(
            "fk_characters_user_id",
            "users",
            ["user_id"],
            ["id"],
            ondelete="SET NULL",
        )


def downgrade() -> None:
    # DESTRUCTIVE: removes campaign membership and campaign/user links from characters
    with op.batch_alter_table("characters") as batch_op:
        batch_op.drop_constraint("fk_characters_user_id", type_="foreignkey")
        batch_op.drop_constraint("fk_characters_campaign_id", type_="foreignkey")
        batch_op.drop_column("user_id")
        batch_op.drop_column("campaign_id")
    op.drop_table("campaign_members")
    op.drop_index("ix_campaigns_join_code", "campaigns")
    op.drop_table("campaigns")
    op.drop_index("ix_users_username", "users")
    op.drop_table("users")
