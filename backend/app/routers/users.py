"""Users router. Username-only: POST /users to get-or-create, then send X-User-Id on later requests."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_async_session
from app.schemas.user import UserCreate
from app.services.user import get_or_create_user

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=dict)
async def create_or_get_user(
    body: UserCreate,
    session: AsyncSession = Depends(get_async_session),
) -> dict:
    """
    Get-or-create user by username. No password.
    Use the returned id as X-User-Id header on campaign and character requests.
    """
    try:
        user = await get_or_create_user(session, body.username)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
    return {
        "success": True,
        "data": {
            "id": str(user.id),
            "username": user.username,
            "display_name": user.display_name,
            "created_at": user.created_at.isoformat(),
        },
    }
