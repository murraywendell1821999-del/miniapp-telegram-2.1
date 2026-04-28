# backend/app/vsesgpt.py
"""Wrapper for VseGPT (OpenAI-compatible) with fallback logic.

The endpoint, key and models are loaded from environment variables.
"""

from __future__ import annotations

import os
from typing import Dict, Any
import httpx

# Environment variables
VSEGPT_ENDPOINT = os.getenv("VSEGPT_ENDPOINT", "https://api.vsegpt.ru/v1/chat/completions")
API_KEY = os.getenv("VSEGPT_API_KEY", "")
PRIMARY_MODEL = os.getenv("VSEGPT_MODEL", "llama-3-70b")
FALLBACK_MODEL = os.getenv("VSEGPT_FALLBACK", "mixtral-8x7b")

class VsesgptError(Exception):
    pass

class ChatClient:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        }

    async def _post(self, payload: Dict[str, Any], model: str) -> Dict[str, Any]:
        payload["model"] = model
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(VSEGPT_ENDPOINT, json=payload, headers=self.headers)
            resp.raise_for_status()
            return resp.json()

    async def send_message(self, messages: list[dict], system_prompt: str | None = None, temperature: float = 0.8, presence_penalty: float = 0.6) -> str:
        payload: Dict[str, Any] = {
            "messages": messages,
            "temperature": temperature,
            "presence_penalty": presence_penalty,
        }
        if system_prompt:
            payload["messages"].insert(0, {"role": "system", "content": system_prompt})
        try:
            resp = await self._post(payload, PRIMARY_MODEL)
            return resp["choices"][0]["message"]["content"]
        except httpx.TimeoutException:
            fallback_resp = await self._post(payload, FALLBACK_MODEL)
            return fallback_resp["choices"][0]["message"]["content"]
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code >= 500:
                fallback_resp = await self._post(payload, FALLBACK_MODEL)
                return fallback_resp["choices"][0]["message"]["content"]
            raise VsesgptError(f"VseGPT error: {exc.response.status_code}") from exc
        except Exception as exc:
            raise VsesgptError(str(exc)) from exc

# Singleton instance for usage across the app
chat_client = ChatClient()
