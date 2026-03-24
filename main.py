from aiogram import types
from aiogram.filters import Command
from bot import dp, bot
from tasks import add_task, get_tasks
from reminders import send_reminders
from weather import get_weather
from news import get_news

from aiogram import executor

@dp.message(Command('start'))
async def start(message: types.Message):
    await message.answer('Привет! Я бот для портфолио.')

@dp.message(Command('task'))
async def new_task(message: types.Message):
    add_task('Проверка портфолио', None)
    await message.answer('Задача добавлена.')

@dp.message(Command('tasks'))
async def list_tasks(message: types.Message):
    tasks_list = get_tasks()
    if not tasks_list:
        await message.answer('Нет задач.')
    else:
        text = '\n'.join([t['task'] for t in tasks_list])
        await message.answer(text)

@dp.message(Command('weather'))
async def weather_cmd(message: types.Message):
    await message.answer(get_weather('Москва'))

@dp.message(Command('news'))
async def news_cmd(message: types.Message):
    news_items = get_news()
    await message.answer('\n'.join(news_items))

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
