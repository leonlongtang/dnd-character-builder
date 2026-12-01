"""
Application configuration. All external URLs and env-based settings live here
so they can be updated in one place if the API or environment changes.
"""
import os
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


@lru_cache
def get_settings() -> "Settings":
    return Settings()


class Settings:
    """Settings loaded from environment. Change .env or env vars to point to a different API or DB."""

    def __init__(self) -> None:
        base = os.getenv("OPEN5E_BASE", "https://api.open5e.com/v2")
        self.OPEN5E_BASE = base.rstrip("/")
        self.DND_API_BASE = self.OPEN5E_BASE  # old name, still read by /health
        # PostgreSQL: postgresql+asyncpg://user:pass@localhost:5432/dnd
        # SQLite:    sqlite+aiosqlite:///./dnd.db
        self.DATABASE_URL: str = os.getenv(
            "DATABASE_URL",
            "sqlite+aiosqlite:///./dnd.db",
        )
