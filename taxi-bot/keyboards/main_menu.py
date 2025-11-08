from telegram import ReplyKeyboardMarkup, ReplyKeyboardRemove

def get_main_keyboard():
    keyboard = [
        ['🚗 Я водитель', '👤 Я пассажир']
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

def get_cancel_keyboard():
    keyboard = [
        ['❌ Отменить']
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def remove_keyboard():
    return ReplyKeyboardRemove()