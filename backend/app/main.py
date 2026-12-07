"""
FastAPI application entry point. Run with: uvicorn app.main:app --reload

Routers: D&D (reference data from DB), campaigns (characters return with the 2024 character API).
"""
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.config import Settings, get_settings
from app.db import get_async_session, init_async_engine
from app.db.base import AsyncSession
from app.routers import campaigns as campaigns_router
from app.routers import characters as characters_router
from app.routers import dnd as dnd_router
from app.routers import users as users_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize DB engine on startup so routes can use get_async_session."""
    init_async_engine()
    yield
    # Shutdown: engine disposal can be added here if needed


app = FastAPI(
    title="D&D Character Builder & Combat Tracker",
    description="API for character creation and (later) combat tracking. D&D 2024 SRD data from Open5e v2.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dnd_router.router, prefix="/dnd")
app.include_router(users_router.router)
app.include_router(campaigns_router.router)
app.include_router(characters_router.router)


@app.get("/")
def root() -> dict[str, str]:
    """Root: API info and links."""
    return {
        "message": "D&D Character Builder API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
async def health(
    settings: Settings = Depends(get_settings),
    session: AsyncSession = Depends(get_async_session),
) -> dict[str, str]:
    """Health check. Confirms app, config, and DB are reachable."""
    await session.execute(text("SELECT 1"))
    return {
        "status": "ok",
        "dnd_api_base": settings.DND_API_BASE,
    }
