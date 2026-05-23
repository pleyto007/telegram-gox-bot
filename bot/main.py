from aiogram import Bot, Dispatcher, types, executor
import logging
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from config import TELEGRAM_TOKEN

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def send_welcome(message: types.Message):
    await message.reply("Hola 👋 ¡Bienvenido/a a DODOX Official Bot!")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
