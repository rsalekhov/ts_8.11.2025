from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_match_keyboard(match_id):
    keyboard = [
        [
            InlineKeyboardButton("✅ Принять", callback_data=f"accept_{match_id}"),
            InlineKeyboardButton("❌ Отклонить", callback_data=f"reject_{match_id}")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)