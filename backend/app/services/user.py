"""User service: get-or-create by username (no password)."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User


async def get_or_create_user(session: AsyncSession, username: str) -> User:
    """Return existing user by username or create a new one. Username is unique."""
    username_clean = username.strip()
    if not username_clean:
        raise ValueError("username must be non-empty")
    result = await session.execute(select(User).where(User.username == username_clean))
    user = result.scalar_one_or_none()
    if user is not None:
        return user
    user = User(username=username_clean)
    session.add(user)
    await session.flush()
    return user
