from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (Message,
                           CallbackQuery)

from app.forms.user import Form
from app.bot.start import get_main_replay_keyboard
import aiosqlite



router = Router()



DB_NAME = 'travel_EG.sql'

async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER,
            name TEXT,
            age INTEGER,
            bio TEXT,
            desired_place TEXT,
            budget INTEGER
            )
        ''')
        await db.commit()



@router.callback_query(F.data == 'start_form')
async def process_form_button(callback: CallbackQuery, state: FSMContext):
    await callback.answer()

    if not isinstance(callback.message, Message):
        return

    await callback.message.answer('Напишите ваше имя:')

    await state.set_state(Form.name)


@router.message(Command('form'))
async def start_form(message: Message, state: FSMContext):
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

@router.message(Form.age, F.text)
async def proccess_bio(message: Message, state: FSMContext):
    if not message.text.isdigit():
                await message.answer('Возраст должен быть числом')
                return
        
    if int(message.text) < 1 or int (message.text) > 100:
        await message.answer('Возраст должен быть от 1 до 100')
        return
    
    await state.update_data(age=int(message.text))
    await message.answer('Введите количество человек и предпочтения по отдыху',
                         parse_mode = 'HTML')
    await state.set_state(Form.bio)

@router.message(Form.bio, F.text)
async def proccess_desired_place(message: Message, state: FSMContext):
    await state.update_data(bio=message.text)
    await message.answer('Введите город, в котором хотите отдохнуть',
                         parse_mode = 'HTML')
    await state.set_state(Form.desired_place)

@router.message(Form.desired_place, F.text)
async def proccess_budget(message: Message, state: FSMContext):
    await state.update_data(desired_place=message.text)
    await message.answer('Введите ваш полный бюджет на поездку',
                         parse_mode = 'HTML')
    await state.set_state(Form.budget)

@router.message(Form.budget, F.text)
async def process_budget(message: Message, state: FSMContext):

    if not message.text.isdigit():
        await message.answer('Бюджет должен быть числом')
        return

    if int(message.text) <= 0:
        await message.answer('Бюджет должен быть больше нуля')
        return

    await state.update_data(budget=int(message.text))
    telegram_id = message.from_user.id
    data = await state.get_data()

    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            '''
            INSERT INTO users (telegram_id, name , age , bio , desired_place , budget)
            VALUES (?, ? , ? , ? , ? , ?)
            ''',
            (telegram_id, data['name'], data['age'], data['bio'], data['desired_place'], data['budget'])
        )

        await db.commit()

    await message.answer(
        f"Анкета готова!\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Предпочтения: {data['bio']}\n"
        f"Город: {data['desired_place']}\n"
        f"Бюджет: {data['budget']}",
        reply_markup=get_main_replay_keyboard()
    )

    await state.clear()
