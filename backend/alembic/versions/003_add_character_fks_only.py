"""Add character FKs only (for DB where 002 partially applied: tables exist, FKs missing).

Revision ID: 003
Revises: 002
Create Date: 2025-02-14

Use when: users, campaigns, campaign_members exist and characters has campaign_id/user_id
but FKs were not created (e.g. 002 failed on SQLite ALTER). Run: alembic stamp 002, then alembic upgrade head.
"""
from typing import Sequence, Union

from alembic import op

revision: str = "003"
down_revision: Union[str, None] = "002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # characters: add FKs only (columns already exist from partial 002). SQLite needs batch mode.
    with op.batch_alter_table("characters") as batch_op:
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
    with op.batch_alter_table("characters") as batch_op:
        batch_op.drop_constraint("fk_characters_user_id", type_="foreignkey")
        batch_op.drop_constraint("fk_characters_campaign_id", type_="foreignkey")
