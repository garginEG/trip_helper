from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (Message,
                            ReplyKeyboardMarkup, 
                            KeyboardButton,
                            InlineKeyboardMarkup,
                            InlineKeyboardButton,
                            CallbackQuery)

router = Router()

def get_form_inline_markup():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text='Заполнить форму', 
                callback_data='start_data'
                )]
        ]
    )
    return keyboard

@router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await message.answer(
        'Привет, этот бот подберет тебе твое путешествие!'
        'Чтобы подобрать тебе путешествие, заполни форму о себе по кнопке ниже.'
        'Мы не теребуем не какие ваши личные данные, кроме возраста и имени',
        parse_mode='HTML',
        reply_markup=get_form_inline_markup()
        )
