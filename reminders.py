from aiogram import types
from tasks import get_tasks

async def send_reminders(bot):
    for task in get_tasks():
        await bot.send_message(chat_id=task.get('chat_id', 0), text=f"Напоминание: {task['task']}")
