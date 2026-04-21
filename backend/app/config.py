# backend/app/config.py
"""Configuration loader for the Echo backend.

Values are read from environment variables. The module exposes a simple
`Settings` dataclass so that other parts of the application can import
``from .config import settings``.
"""

from __future__ import annotations

from dataclasses import dataclass
from os import environ

from dotenv import load_dotenv

load_dotenv()  # load .env if present

@dataclass
class Settings:
    telegram_bot_token: str = environ.get("TELEGRAM_BOT_TOKEN", "")
    n8n_domain: str = environ.get("N8N_DOMAIN", "")
    # Additional settings can be added here.

settings = Settings()
