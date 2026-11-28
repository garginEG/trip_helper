import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.filters import Command
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup
from dotenv import load_dotenv
from app.handlers.routes import router

load_dotenv(Path(__file__).resolve().parent / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN в файле .env")

dp = Dispatcher()
dp.include_router(router)


async def main():
    session = AiohttpSession(
        proxy="http://127.0.0.1:10809"
    )

    async with Bot(token=BOT_TOKEN, session=session) as bot:
        print("Бот запущен!")
        await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    