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
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
