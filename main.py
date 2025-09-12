import handlers

from loader import bot

# запуск
if __name__ == "__main__":

    print('start bot')
    bot.infinity_polling(skip_pending=True)

