<<<<<<< HEAD
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from bot.handlers import start, digest, settings
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")  # В файле .env должно быть BOT_TOKEN=<токен>

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Регистрируем все роутеры
    dp.include_router(start.router)
    dp.include_router(digest.router)
    dp.include_router(settings.router)

    print("Бот запущен")
=======
import asyncio
import logging
from aiogram import Bot, Dispatcher
from bot.config import Config
from database import init_db
from bot.handlers import start, digest, settings, search, help

async def main():
    logging.basicConfig(level=logging.INFO)
    init_db()

    bot = Bot(token=Config.TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()
    dp.include_routers(start.router, digest.router, settings.router, search.router, help.router)

    await bot.delete_webhook(drop_pending_updates=True)
>>>>>>> 88e30a5 (Теги не работют!!!)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
