"""Add spells column to characters.

Revision ID: 005
Revises: 004
Create Date: 2025-02-25

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "005"
down_revision: Union[str, None] = "004"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("characters", sa.Column("spells", sa.JSON(), nullable=True))
    # Backfill existing rows (SQLite: use '[]'; PostgreSQL accepts '[]' or '[]'::jsonb)
    op.execute("UPDATE characters SET spells = '[]' WHERE spells IS NULL")


def downgrade() -> None:
    # DESTRUCTIVE: drops column spells
    op.drop_column("characters", "spells")
