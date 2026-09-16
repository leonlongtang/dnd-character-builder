"""Initial schema: reference tables (dnd_*) and characters.

Revision ID: 001
Revises:
Create Date: 2025-02-14

"""
from typing import Sequence, Union

from alembic import op

from app.db.base import Base
import app.db.models  # noqa: F401 — register all tables with Base.metadata

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create all tables from Base.metadata (reference tables + characters)."""
    bind = op.get_bind()
    Base.metadata.create_all(bind)


def downgrade() -> None:
    """Drop all tables. DESTRUCTIVE: removes all reference and character data."""
    bind = op.get_bind()
    Base.metadata.drop_all(bind)
