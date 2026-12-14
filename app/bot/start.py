from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

router = Router()


def get_form_inline_markup():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Заполнить форму",
                    callback_data="start_form",
                )
            ]
        ]
    )


@router.message(Command("start"))
async def start(message: Message, state: FSMContext):
    await message.answer(
        "Привет, этот бот подберет тебе твое путешествие!\n"
        "Чтобы подобрать тебе путешествие, заполни форму о себе по кнопке ниже.\n"
        "Мы не требуем никакие ваши личные данные, кроме возраста и имени",
        parse_mode="HTML",
        reply_markup=get_form_inline_markup(),
    )
