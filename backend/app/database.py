"""Async database setup for FastAPI.

This module creates an async SQLAlchemy engine and a session factory.
It also provides a helper to create tables from the models.
"""

from __future__ import annotations

import os
import asyncio
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from .models import Base

# Read database URL from env or use a default SQLite for dev
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql+asyncpg://postgres:postgres@db:5432/echo"
)

engine = create_async_engine(DATABASE_URL, echo=False, future=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# УБРАЛИ декоратор @asynccontextmanager
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Provide an async session for dependency injection.

    The session is automatically closed after the request.
    """
    async with AsyncSessionLocal() as session:
        yield session

async def init_models() -> None:
    """Create all tables. Intended to run on startup.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Helper to run init on script execution
if __name__ == "__main__":
    asyncio.run(init_models())
