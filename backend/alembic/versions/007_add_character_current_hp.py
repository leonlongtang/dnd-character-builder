"""Add current_hp column to characters.

Revision ID: 007
Revises: 006
Create Date: 2025-02-25

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "007"
down_revision: Union[str, None] = "006"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("characters", sa.Column("current_hp", sa.Integer(), nullable=True))


def downgrade() -> None:
    # DESTRUCTIVE: drops column current_hp
    op.drop_column("characters", "current_hp")
