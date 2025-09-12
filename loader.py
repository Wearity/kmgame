from telebot import TeleBot

from config.configuration import TOKEN

bot = TeleBot(token=TOKEN, skip_pending=True, parse_mode="HTML", disable_notification=True)
