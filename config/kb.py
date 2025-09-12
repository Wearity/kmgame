import random

import emoji
from telebot import types



def start_kb():
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("🖥️ Профиль", callback_data="profile"),
        #types.InlineKeyboardButton("📡 Задания", callback_data="tasks"),
        #types.InlineKeyboardButton("💾 Фрагмент", callback_data="fragment"),
        #types.InlineKeyboardButton("🔓 Доксбин", callback_data="doxbin"),
        #types.InlineKeyboardButton("💰 Маркет", callback_data="market")
    )
    return markup
def create_admin_keyboard(admin_names, page=0, user_id=None):
    markup = types.InlineKeyboardMarkup()
    for i in range(page * 4, min((page + 1) * 4, len(admin_names))):
        markup.add(types.InlineKeyboardButton(admin_names[i], callback_data=f"admin_{user_id}_{i}"))
    if page > 0:
        markup.add(types.InlineKeyboardButton("Назад", callback_data=f"back_{user_id}_{page - 1}"))
    if (page + 1) * 4 < len(admin_names):
        markup.add(types.InlineKeyboardButton("Вперед", callback_data=f"next_{user_id}_{page + 1}"))
    return markup


def trtlfeed(user_id):
    # Create an inline keyboard with a "Feed" button
    markup = types.InlineKeyboardMarkup(row_width=1)
    feed_button = types.InlineKeyboardButton("Покормить👶", callback_data='feedtrtl')
    drink_button = types.InlineKeyboardButton("Выпить эликсир🧪", callback_data='drinkpotion')
    back = types.InlineKeyboardButton('Назад', callback_data=f'mback_{user_id}')
    markup.add(feed_button, drink_button, back)
    return markup


def cl_btns(user_id):
    collect_leaves_button = types.InlineKeyboardButton(text="Собрать листочки",
                                                       callback_data=f"collectleaves_{user_id}")
    plant_button = types.InlineKeyboardButton(text="Посадить растение", callback_data=f"plant_{user_id}")
    back = types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}')

    keyboard = types.InlineKeyboardMarkup(row_width=1)
    keyboard.add(collect_leaves_button, plant_button, back)

    return keyboard


def infokb():
    markup = types.InlineKeyboardMarkup(row_width=2)
    info_button = types.InlineKeyboardButton(text="Информация",
                                             url="https://telegra.ph/Gajd-po-botu-CHerepashonok-SHelbi-05-03")
    markup.add(info_button)

    return markup


def potionkb():
    markup = types.InlineKeyboardMarkup(row_width=1)
    b1 = types.InlineKeyboardButton(text="Выпить эликсир🧪", callback_data="drinkpotion")
    markup.add(b1)
    return markup


def duelkb(user_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton('цифровая', callback_data='cb')
    b2 = types.InlineKeyboardButton('эмодзи', callback_data='imodzi')
    b3 = types.InlineKeyboardButton('Топ', callback_data=f'dueltop_{user_id}')
    markup.add(b1, b2, b3)
    return markup


def dueltopkb(user_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton('🏆', callback_data=f'topwin_{user_id}')
    b2 = types.InlineKeyboardButton('🧨', callback_data=f'toploser_{user_id}')
    b3 = types.InlineKeyboardButton('⬆️', callback_data=f'back_{user_id}')
    markup.add(b1, b2, b3)
    return markup


def dueltopkbtwo(user_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton('🎖', callback_data=f'back_{user_id}')
    b2 = types.InlineKeyboardButton('🧨', callback_data=f'toploser_{user_id}')
    b3 = types.InlineKeyboardButton('⬆️', callback_data=f'back_{user_id}')
    markup.add(b1, b2, b3)
    return markup


def dueltopkbthree(user_id):
    markup = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton('🎖', callback_data=f'back_{user_id}')
    b2 = types.InlineKeyboardButton('🏆', callback_data=f'topwin_{user_id}')
    b3 = types.InlineKeyboardButton('⬆️', callback_data=f'back_{user_id}')
    markup.add(b1, b2, b3)
    return markup


# -----------------=Инвентарь=----------
def armorkb():
    markup = types.InlineKeyboardMarkup(row_width=1)
    item_sword = types.InlineKeyboardButton('Меч', callback_data='sword')
    item_bow = types.InlineKeyboardButton('Лук', callback_data='bow')
    item_poleaxe = types.InlineKeyboardButton('Секира', callback_data='poleaxe')
    item_bloodyfan = types.InlineKeyboardButton('Кровавый Веер', callback_data='bloodyfan')
    item_trident = types.InlineKeyboardButton('Огненный Трезубец', callback_data='trident')
    markup.add(item_sword, item_bow, item_poleaxe, item_bloodyfan, item_trident)
    return markup


# -----------------=Озера=------------
def lakes(user_id):
    markup = types.InlineKeyboardMarkup(row_width=1)
    itembtn1 = types.InlineKeyboardButton('Голубое💧', callback_data='blue_lake')
    itembtn2 = types.InlineKeyboardButton('Кровавое 🩸', callback_data='blood_lake')
    itembtn3 = types.InlineKeyboardButton('Огненное🔥', callback_data='fire_lake')
    markup.add(itembtn1, itembtn2, itembtn3)
    markup.add(types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}'))
    return markup


def blue_lake(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сразиться', callback_data='fight_blue_lake'))
    markup.add(types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}'))
    return markup


def blood_lake(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сразиться', callback_data='fight_blood_lake'))
    markup.add(types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}'))
    return markup


def fire_lake(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Сразиться', callback_data='fight_fire_lake'))
    markup.add(types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}'))
    return markup

#-----МАГАЗИН------
def pricekb():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Список', url='https://telegra.ph/Trejdy-resursami-05-20'))
    return markup
#-----МЕНЮ-------
def menukb(user_id):
    gift_emojis = [
        '🍪', '🍬', '🍫', '🍕', '🍔', '🍟', '🍿', '🧁'
    ]

    random_gift = random.choice(gift_emojis)
    markup = types.InlineKeyboardMarkup(row_width=2)
    b1 = types.InlineKeyboardButton(text='🌎 Профиль', callback_data=f'mprof_{user_id}')
    b2 = types.InlineKeyboardButton(text='🐢 Черепашка', callback_data=f'mtrtl_{user_id}')
    b3 = types.InlineKeyboardButton(text='💬 Болталка', callback_data=f'mboltalka_{user_id}')
    b4 = types.InlineKeyboardButton(text='🌲 Теплица', callback_data=f'mteplitsa_{user_id}')
    b5 = types.InlineKeyboardButton(text='💰 Донат', callback_data=f'mdonat_{user_id}')
    b6 = types.InlineKeyboardButton(text='🛒 Магазин', callback_data=f'mshop_{user_id}')
    b7 = types.InlineKeyboardButton(text='🎒 Инвентарь', callback_data=f'minv_{user_id}')
    b8 = types.InlineKeyboardButton(text='🛡 Снаряжение', callback_data=f'marm_{user_id}')
    b9 = types.InlineKeyboardButton(text='🌊 Озера', callback_data=f'mlakes_{user_id}')
    b10 = types.InlineKeyboardButton(text=f'{random_gift} Бонусы', callback_data=f'mbonus_{user_id}')

    markup.add(b1, b2, b3, b4, b5, b6, b7, b8, b9, b10)
    return markup
def mbonus(user_id):
    markup = types.InlineKeyboardMarkup(row_width=1)
    b1 = types.InlineKeyboardButton(text='🎁 Ежедневный', callback_data=f'dailybonus_{user_id}')
    b2 = types.InlineKeyboardButton(text='✔️ Верификация', callback_data='nety')
    b3 = types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}')
    markup.add(b1, b2, b3)
    return markup
def mback(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}'))
    return markup

def boltalkakb(user_id):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text='Вкл обычную', callback_data=f'usuallytell_{user_id}'))
    markup.add(types.InlineKeyboardButton(text='Вкл вип', callback_data=f'viptell_{user_id}'))
    markup.add(types.InlineKeyboardButton(text='Выключить', callback_data=f'ofalltell_{user_id}'))
    markup.add(types.InlineKeyboardButton(text='Назад', callback_data=f'mback_{user_id}'))
    return markup