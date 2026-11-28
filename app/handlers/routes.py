from aiogram import Router , F
from aiogram.filters import Command
from aiogram.types import (Message , 
                           ReplyKeyboardMarkup , 
                           KeyboardButton ,
                           CallbackQuery ,  
                           InlineKeyboardMarkup ,
                           InlineKeyboardButton
                           )

from forms.user import Form
from aiogram.fsm.context import FSMContext

router = Router()


@router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await message.answer(
        'Напишите ваше имя:',
        parse_mode='HTML'
    )
    await state.set_state(Form.name)

@router.message(Form.name, F.text)
async def proccess_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите ваш возраст:',
                         parse_mode = 'HTML')
    await state.set_state(Form.age)
