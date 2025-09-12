from loader import bot
from utils.database.db import get_full_profile


# Заголовок и разделители
HEADER = f"""
+{"-" * 30}+
|      DOX FILE CLASSIFIED     |
|                        
"""

FOOTER = f"""
|       
|      DATA EXPOSED              |
+{"-" * 30}+
"""

# Путь к PNG-файлу (теперь он нужен!)
PNG_IMAGE_PATH = "ghost.png"  # ← убедись, что файл лежит здесь


@bot.callback_query_handler(func=lambda call: call.data == "profile")
def profile_callback_handler(call):
    user_id = call.from_user.id
    profile = get_full_profile(user_id)

    if not profile:
        bot.answer_callback_query(call.id, "❌ Профиль не найден", show_alert=True)
        return

    # Распаковка данных
    avatar, nick, lvl, exp, exp_max, username, nft_uname, phone, money, liq, nft_gifts, is_prem, prem_emoji = profile
    display_nick = f"{nick} {prem_emoji}" if is_prem else nick
    phone_map = {'Анон': 'ANON', 'Физ': 'PHYS SIM', 'Валид': 'VALIDATED'}
    phone_display = phone_map.get(phone, 'UNKNOWN')

    data_lines = [
        ("HANDLE:", display_nick),
        ("LVL:", f"{lvl}/100"),
        ("USERNAME:", f"@{username or 'N/A'}{f' // NFT: {nft_uname}' if nft_uname else ''}"),
        ("PHONE:", phone_display),
        ("BALANCE:", f"${money:,}"),
        ("LIQUIDS:", f"{liq} TARGETS NEUTRALIZED"),
        ("NFT GIFTS:", f"{nft_gifts} WAREZ UNLOCKED"),
    ]

    # Формируем текстовое сообщение (caption)
    message_text = HEADER

    for label, value in data_lines:
        message_text += f">> {label:<12} {value}\n"

    message_text += FOOTER

    # Проверяем наличие файла ghost.png
    try:
        with open(PNG_IMAGE_PATH, "rb") as photo:
            # Отправляем фото с caption
            bot.send_photo(
                chat_id=call.message.chat.id,
                photo=photo,
                caption=message_text,
                parse_mode="Markdown"
            )
    except FileNotFoundError:
        bot.send_message(
            call.message.chat.id,
            f"⚠️ Файл `{PNG_IMAGE_PATH}` не найден! Убедитесь, что он лежит в корне проекта."
        )

    bot.answer_callback_query(call.id)