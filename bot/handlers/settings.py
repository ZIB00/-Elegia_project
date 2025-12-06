from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("settings"))
async def settings(message: Message):
    # Здесь будет логика настроек пользователя
    await message.answer("Настройки бота пока не реализованы")
