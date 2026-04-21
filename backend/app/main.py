"""FastAPI application entry point.

The app wires the routers, sets up the async DB session and a startup
event that ensures tables exist.
"""

from __future__ import annotations

from fastapi import FastAPI, Depends

from .database import get_db, init_models
from . import router

app = FastAPI(title="Echo TMA Backend")

app.include_router(router.api_router)

@app.on_event("startup")
async def startup() -> None:
    await init_models()

# The actual API logic lives in router.py. For brevity, only a ping endpoint
# is provided here. Full implementation will be added in subsequent steps.
