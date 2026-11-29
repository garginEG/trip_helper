from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.forms.user import Form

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
    if not message.text.isdigit():
            await message.answer('Возраст должен быть числом')
            return
    
    if int(message.text) < 1 or int (message.text) > 100:
        await message.answer('Возраст должен быть от 1 до 100')
        return
    await state.update_data(name=message.text)
    await message.answer('Введите ваш возраст:',
                         parse_mode = 'HTML')
    await state.set_state(Form.age)

@router.message(Form.age, F.text)
async def proccess_bio(message: Message, state: FSMContext):
    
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
    if not message.text.isdigit():
            await message.answer('Бюджет должен быть числом')
            return
    
    if int(message.text) <= 0:
        await message.answer('Бюджет не может быть равен нулю')
        return
    
    await state.update_data(desired_place=message.text)
    await message.answer('Введите ваш полный бюджет на поездку',
                         parse_mode = 'HTML')
    await state.set_state(Form.budget)


    data = await state.get_data()
    name = data['name']
    age = data['age']
    bio = data['bio']
    desired_place = data['desired_place']
    budget = data['budget']

    await message.answer(f'Анкета готова! \n Имя: {name} \n Возраст: {age} \n Предпочтения: {bio} \n Город: {desired_place} \n Бюджет: {budget} ')