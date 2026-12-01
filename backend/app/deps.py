"""Shared FastAPI dependencies (e.g. current user from header)."""

from uuid import UUID

from fastapi import Header, HTTPException


def get_current_user_id(x_user_id: str | None = Header(None, alias="X-User-Id")) -> UUID:
    """
    Require X-User-Id header (UUID). Use for POST /campaigns, POST /campaigns/join, POST /characters.
    Client gets user id from POST /users.
    """
    if not x_user_id:
        raise HTTPException(
            status_code=401,
            detail="Missing X-User-Id header. Call POST /users with a username first.",
        )
    try:
        return UUID(x_user_id)
    except ValueError as e:
        raise HTTPException(status_code=401, detail="Invalid X-User-Id: must be a UUID.") from e


def get_optional_user_id(x_user_id: str | None = Header(None, alias="X-User-Id")) -> UUID | None:
    """Like get_current_user_id, but anonymous callers (no or invalid header) get None."""
    if not x_user_id:
        return None
    try:
        return UUID(x_user_id)
    except ValueError:
        return None
