import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from dotenv import load_dotenv

from app.bot.start import router as start_router
from app.handlers.routes import router as form_router, init_db

load_dotenv(Path(__file__).resolve().parent / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN в файле .env")

dp = Dispatcher()
dp.include_router(start_router)
dp.include_router(form_router)


async def main():
    await init_db()
    session = AiohttpSession(
        proxy="http://127.0.0.1:10809"
    )

    async with Bot(token=BOT_TOKEN, session=session) as bot:
        print("Бот запущен!")
        await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    