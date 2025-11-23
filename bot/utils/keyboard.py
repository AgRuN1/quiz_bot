from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def generate_options_keyboard(answer_options: list, right_answer: int):
    builder = InlineKeyboardBuilder()
    for option in answer_options:
        builder.add(InlineKeyboardButton(
            text=option.answer,
            callback_data="right_answer" if option.id == right_answer else "wrong_answer")
        )
    builder.adjust(1)
    return builder.as_markup()