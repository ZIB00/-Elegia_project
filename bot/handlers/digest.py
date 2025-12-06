from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("digest"))
async def digest(message: Message):
    # Здесь будет логика формирования новостной подборки
    news_text = "Вот твоя подборка новостей на сегодня!"
    await message.answer(news_text)
