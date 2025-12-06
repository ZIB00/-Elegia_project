from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def sample_keyboard():
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Пример", callback_data="example")]
        ]
    )
    return kb