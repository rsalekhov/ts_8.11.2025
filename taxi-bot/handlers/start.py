from telegram import Update
from telegram.ext import ContextTypes
from keyboards.main_menu import get_main_keyboard
from utils.states import States


async def start(update: Update, context: Update) -> int:
    user = update.message.from_user

    welcome_text = f"""
👋 Привет, {user.first_name}!

Я бот для поиска попутчиков в поездках.

Выберите вашу роль:
• 🚗 Водитель - ищете пассажиров
• 👤 Пассажир - ищете водителя
    """

    await update.message.reply_text(
        welcome_text,
        reply_markup=get_main_keyboard()
    )

    return States.SELECTING_ROLE