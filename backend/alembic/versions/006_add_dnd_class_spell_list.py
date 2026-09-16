"""Add dnd_class_spell_list table for class-specific spell lists.

Revision ID: 006
Revises: 005
Create Date: 2025-02-25

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "006"
down_revision: Union[str, None] = "005"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "dnd_class_spell_list",
        sa.Column("class_index", sa.String(128), nullable=False),
        sa.Column("spell_indices", sa.JSON(), nullable=False),
        sa.PrimaryKeyConstraint("class_index"),
    )


def downgrade() -> None:
    op.drop_table("dnd_class_spell_list")
