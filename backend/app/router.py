"""Basic router for the Echo backend.

Currently exposes a health‑check endpoint. Additional routes will be
added as the project grows.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from .database import get_db
from sqlalchemy.ext.asyncio import AsyncSession

api_router = APIRouter(prefix="/api", tags=["api"])

@api_router.get("/ping")
async def ping(db: AsyncSession = Depends(get_db)) -> dict:
    """Return a simple JSON response to confirm the service is running.

    The DB dependency is included to illustrate how the session would be
    used in real endpoints.
    """
    return {"status": "ok"}
