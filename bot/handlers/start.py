from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет! Я бот для рассылки новостей. Используй команды:\n"
        "/digest — получить подборку\n"
        "/settings — настройки"
    )
