from telegram import Update
from telegram.ext import ContextTypes
from database import db
from models import Driver, Passenger, Match
from utils.states import States
from keyboards.main_menu import get_main_keyboard


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Отмена и возврат в главное меню"""
    user = update.message.from_user
    session = db.get_session()

    try:
        # Находим пользователя в обеих таблицах
        driver = session.query(Driver).filter(Driver.user_id == user.id).first()
        passenger = session.query(Passenger).filter(Passenger.user_id == user.id).first()

        # Очищаем ВСЕ совпадения где участвует этот пользователь
        if driver:
            session.query(Match).filter(Match.driver_id == driver.id).delete()
            driver.status = 'active'

        if passenger:
            session.query(Match).filter(Match.passenger_id == passenger.id).delete()
            passenger.status = 'active'

        session.commit()

        await update.message.reply_text(
            "❌ Действие отменено. Возврат в главное меню.",
            reply_markup=get_main_keyboard()
        )

    except Exception as e:
        session.rollback()
        await update.message.reply_text("❌ Произошла ошибка при отмене")
    finally:
        session.close()
        context.user_data.clear()

    return States.SELECTING_ROLE


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать справку"""
    help_text = """
🤖 *Помощь по боту*

*Как это работает:*
1️⃣ Выберите роль - водитель или пассажир
2️⃣ Введите начальную и конечную точки маршрута  
3️⃣ Бот автоматически найдет подходящих попутчиков
4️⃣ Свяжитесь с ними через username

*Команды:*
/start - начать работу
/cancel - отменить текущее действие  
/help - показать эту справку

*Пример маршрута:*
Начальная точка: Москва
Конечная точка: Санкт-Петербург
"""
    await update.message.reply_text(help_text, parse_mode='Markdown')