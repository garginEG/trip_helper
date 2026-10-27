from aiogram import Router , F
from aiogram.filters import Command
from aiogram.types import (Message , 
                           ReplyKeyboardMarkup , 
                           KeyboardButton ,
                           CallbackQuery ,  
                           InlineKeyboardMarkup ,
                           InlineKeyboardButton
                           )

router = Router()


def get_main_replay_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='О боте')],
            [KeyboardButton(text='Перезагрузить бота') , KeyboardButton(text='Помощь')]
        ],
        resize_keyboard=True
    )

    return keyboard

def get_main_inline_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='О боте' , callback_data='about')] , 
            [InlineKeyboardButton(text='Перезагрузить бота' , callback_data='start') , InlineKeyboardButton(text='Помощь' , callback_data='help')],
            [InlineKeyboardButton(text='Написать разработчику сайта' , url='https://t.me/benzogenger')]
        ], 
        
    )

    return keyboard

@router.callback_query(F.data == '')
async def inline_help(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer('Ты нажал кнопку «Помощь»!')

# @router.callback_query(lambda c: c.data == 'start_inline')
# async def proccess_start_inline(callback: CallbackQuery):
#     await start()



@router.message(Command('start'))
@router.message(F.text.lower() == 'перезагрузить бота')
async def start(message: Message):
    user_name = message.from_user.first_name

    await message.answer(

        f"Привет, {user_name}!\n\n"
        "Я бот-помощник для планирования путешествий. ✈️\n\n"
        "Сейчас ведутся технические работы, поэтому "
        "временно я не могу выполнять свои функции.\n\n"
        "Спасибо за понимание! ❤️"
        'Для получения списка команд, введите /help' ,
    
    reply_markup=get_main_inline_keyboard()
    )

@router.message(Command('help'))
@router.message(F.text.lower() == 'помощь')
async def help(message: Message):
    await message.answer('Команды:\n */start - запустить бота\n /help - список команд \n /about - О нас и о проекте*' ,
    parse_mode='Markdown' ,
    reply_markup=get_main_replay_keyboard())



@router.message(Command('about'))
@router.message(F.text.lower() == 'о боте')
async def about(message: Message):
    await message.answer(
    'Этот бот был создан для личного проекта, для личного использования. \nНо я думаю что он может быть <i>полезным для многих людей</i>, по этому я буду совершенствовать его, ' \
    'добавлять новые функции, и в будущем, подключу AI \n\n Свои предложения по сотруднечиству или новые идеи для бота: \n Можете писать сюда: @benzogenger'
     , parse_mode='HTML')

@router.message()
async def txt_msg(message: Message):
    await message.answer('Я не понимаю, что вы написали. \nПожалуйста, используйте команды /start, /help или /about')
