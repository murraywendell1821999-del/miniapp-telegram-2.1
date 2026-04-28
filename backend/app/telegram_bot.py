# backend/app/telegram_bot.py
"""Minimal Telegram bot that forwards messages to VseGPT and returns responses.
"""

from __future__ import annotations

import aiohttp
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import BotCommand, Message

from .config import settings
from .router import CHARACTER_PROFILES, DEFAULT_SYSTEM
from .vsesgpt import chat_client

WEBAPP_URL = f"https://{settings.n8n_domain}" if settings.n8n_domain else "http://localhost"

# Initialize bot
bot = Bot(token=settings.telegram_bot_token, parse_mode="HTML")
dp = Dispatcher()

async def set_bot_menu(bot: Bot) -> None:
    """Set the bot's menu button to a WebApp via direct Telegram API call."""
    url = f"https://api.telegram.org/bot{settings.telegram_bot_token}/setMyChatMenuButton"
    params = {
        "chat_id": bot.id,
        "type": "web_app",
        "web_app": {"url": WEBAPP_URL},
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=params) as resp:
            result = await resp.json()
            if not result.get("ok"):
                print(f"Warning: setMyChatMenuButton failed: {result}")

@dp.message(CommandStart())
async def start(msg: Message):
    await msg.answer("Привет! Я виртуальный спутник. Пиши, что хочешь обсудить.")

@dp.message()
async def echo(msg: Message):
    user_msg = msg.text or ""
    profile = CHARACTER_PROFILES.get("astral")
    system_prompt = profile["system"] if profile else DEFAULT_SYSTEM
    reply = await chat_client.send_message([
        {"role": "user", "content": user_msg}
    ], system_prompt=system_prompt)
    await msg.answer(reply)

async def setup_bot(bot: Bot):
    await bot.set_my_commands([
        BotCommand(command="start", description="Открыть меню"),
    ])
    await set_bot_menu(bot)

if __name__ == "__main__":
    import asyncio

    async def main():
        await setup_bot(bot)
        await dp.start_polling(bot, startup_graceful=60)

    asyncio.run(main())
