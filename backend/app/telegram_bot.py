# backend/app/telegram_bot.py
"""Minimal Telegram bot that forwards messages to VseGPT and returns responses.

The bot expects the TELEGRAM_BOT_TOKEN in config. It uses python-telegram-bot
v20. The handler demonstrates the core flow:
1. Receive user text.
2. Build system prompt based on character.
3. Call chat_client.send_message.
4. Reply back.
"""

from __future__ import annotations

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.utils.markdown import hbold

from .config import settings
from .vsesgpt import chat_client

# Initialize bot
bot = Bot(token=settings.telegram_bot_token, parse_mode="HTML")
dp = Dispatcher()

@dp.message(CommandStart())
async def start(msg: Message):
    await msg.answer("Привет! Я виртуальный спутник. Пиши, что хочешь обсудить.")

@dp.message()
async def echo(msg: Message):
    # For demo, use a static system prompt; in full app we would pick character
    system_prompt = "Ты дружелюбный собеседник, отвечай коротко и без списков."
    user_msg = msg.text or ""
    reply = await chat_client.send_message([
        {"role": "user", "content": user_msg}
    ], system_prompt=system_prompt)
    await msg.answer(reply)

if __name__ == "__main__":
    import asyncio
    asyncio.run(dp.start_polling(bot))
