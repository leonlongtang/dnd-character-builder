"""
Async database engine and session. Used by FastAPI (get_async_session) and by the seed script.
"""
from collections.abc import AsyncGenerator
from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import get_settings


class Base(DeclarativeBase):
    """Declarative base for all models."""


# Engine and session factory. Initialized with DATABASE_URL when needed.
_engine: Any = None
async_session_factory: async_sessionmaker[AsyncSession] | None = None


def init_async_engine(database_url: str | None = None) -> None:
    """Create async engine and session factory. Idempotent; safe to call once at startup."""
    global _engine, async_session_factory
    if _engine is not None:
        return
    url = database_url or get_settings().DATABASE_URL
    # SQLite: enable foreign keys and use aiosqlite
    connect_args: dict[str, Any] = {}
    if url.startswith("sqlite"):
        connect_args["check_same_thread"] = False
    _engine = create_async_engine(
        url,
        echo=False,
        connect_args=connect_args,
    )
    async_session_factory = async_sessionmaker(
        _engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency: yield an async session. Call init_async_engine() before first use."""
    if async_session_factory is None:
        init_async_engine()
    assert async_session_factory is not None
    async with async_session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()
