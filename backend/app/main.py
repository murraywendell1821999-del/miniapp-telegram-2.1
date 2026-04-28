from __future__ import annotations

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware 
from .database import get_db, init_models
from . import router

app = FastAPI(title="Echo TMA Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)

app.include_router(router.api_router)

@app.on_event("startup")
async def startup() -> None:
    await init_models()

