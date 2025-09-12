# db.py — только профиль
import sqlite3

conn = sqlite3.connect('utils/database/users.db', check_same_thread=False)
cursor = conn.cursor()

# Создаём таблицу, если не существует
cursor.execute('''
    CREATE TABLE IF NOT EXISTS profile (
        user_id INTEGER PRIMARY KEY,
        avatar TEXT DEFAULT '👤',
        nickname TEXT NOT NULL,
        level INTEGER DEFAULT 1,
        exp INTEGER DEFAULT 0,
        exp_max INTEGER DEFAULT 500,
        username TEXT,
        nft_username TEXT,
        phone_type TEXT DEFAULT 'Анон',
        money INTEGER DEFAULT 0,
        liquidations INTEGER DEFAULT 0,
        nft_gifts INTEGER DEFAULT 0,
        is_premium BOOLEAN DEFAULT 0,
        premium_emoji TEXT DEFAULT '💎'
    )
''')
conn.commit()


# --------- Проверка и создание профиля ---------
def get_profile(user_id):
    cursor.execute("SELECT * FROM profile WHERE user_id = ?", (user_id,))
    return cursor.fetchone()


def create_profile(user_id, nickname, username=None):
    cursor.execute('''
        INSERT OR IGNORE INTO profile (user_id, nickname, username)
        VALUES (?, ?, ?)
    ''', (user_id, nickname, username))
    conn.commit()


def update_profile_field(user_id, field, value):
    cursor.execute(f"UPDATE profile SET {field} = ? WHERE user_id = ?", (value, user_id))
    conn.commit()


# --------- Удобные сеттеры ---------
def set_nickname(user_id, nickname):
    update_profile_field(user_id, 'nickname', nickname)


def set_avatar(user_id, avatar):
    update_profile_field(user_id, 'avatar', avatar)


def set_level_exp(user_id, level, exp, exp_max=500):
    update_profile_field(user_id, 'level', level)
    update_profile_field(user_id, 'exp', exp)
    update_profile_field(user_id, 'exp_max', exp_max)


def set_username(user_id, username):
    update_profile_field(user_id, 'username', username)


def set_nft_username(user_id, nft_username):
    update_profile_field(user_id, 'nft_username', nft_username)


def set_phone_type(user_id, phone_type):
    if phone_type in ['Анон', 'Физ', 'Валид']:
        update_profile_field(user_id, 'phone_type', phone_type)


def set_money(user_id, money):
    update_profile_field(user_id, 'money', money)


def add_money(user_id, amount):
    cursor.execute("UPDATE profile SET money = money + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()


def set_liquidations(user_id, count):
    update_profile_field(user_id, 'liquidations', count)


def add_liquidations(user_id, amount=1):
    cursor.execute("UPDATE profile SET liquidations = liquidations + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()


def set_nft_gifts(user_id, count):
    update_profile_field(user_id, 'nft_gifts', count)


def add_nft_gifts(user_id, amount=1):
    cursor.execute("UPDATE profile SET nft_gifts = nft_gifts + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()


def set_premium(user_id, is_premium, emoji='💎'):
    update_profile_field(user_id, 'is_premium', int(is_premium))
    if is_premium:
        update_profile_field(user_id, 'premium_emoji', emoji)


# --------- Геттеры ---------
def get_nickname(user_id):
    cursor.execute("SELECT nickname FROM profile WHERE user_id = ?", (user_id,))
    res = cursor.fetchone()
    return res[0] if res else None


def get_full_profile(user_id):
    cursor.execute('''
        SELECT avatar, nickname, level, exp, exp_max, username, nft_username,
               phone_type, money, liquidations, nft_gifts, is_premium, premium_emoji
        FROM profile WHERE user_id = ?
    ''', (user_id,))
    return cursor.fetchone()