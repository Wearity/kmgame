from loader import bot
from utils.database.db import *
from config.kb import start_kb  # ← твоя клава

@bot.message_handler(commands=['start'])
def begin_handler(message):
    user_id = message.from_user.id
    name = message.from_user.first_name or "User"
    username = message.from_user.username

    create_profile(user_id, name, username)


    bot.send_message(
        message.chat.id,
        "👋 Привет! Выбери действие:",
        reply_markup=start_kb()
    )