from telegram import Update
from telegram.ext import ContextTypes
from utils.states import States
from database import db
from models import Driver
from utils.matching import find_matches_for_driver, find_matches_for_passenger
from keyboards.main_menu import get_cancel_keyboard
import asyncio


async def driver_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    await update.message.reply_text(
        "🚗 Отлично! Вы выбрали роль водителя.\n\n"
        "Введите начальную точку вашего маршрута:",
        reply_markup=get_cancel_keyboard()
    )
    return States.DRIVER_ENTER_START


async def driver_enter_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data['driver_start'] = update.message.text.strip().lower()
    await update.message.reply_text(
        "Начальная точка сохранена.\n\n"
        "Теперь введите конечную точку маршрута:"
    )
    return States.DRIVER_ENTER_END


async def driver_enter_end(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    end_point = update.message.text.strip().lower()
    user = update.message.from_user
    session = db.get_session()

    try:
        driver = session.query(Driver).filter(Driver.user_id == user.id).first()
        if not driver:
            driver = Driver(
                user_id=user.id,
                chat_id=update.message.chat_id,
                username=user.username,
                start_point=context.user_data['driver_start'],
                end_point=end_point,
                status='active'
            )
            session.add(driver)
        else:
            driver.start_point = context.user_data['driver_start']
            driver.end_point = end_point
            driver.status = 'active'

        session.commit()

        print(f"[DRIVER] ✅ Водитель сохранен: ID={driver.id}, ChatID={driver.chat_id}, Маршрут: {driver.start_point}→{driver.end_point}")

        # ✅ ЗАПУСК ПОИСКА В ОБЕ СТОРОНЫ
        await asyncio.sleep(0.5)
        await find_matches_for_driver(driver.id)  # Ищем пассажиров для этого водителя
        await find_matches_for_passenger(driver.id)  # Ищем водителей для всех пассажиров

        await update.message.reply_text(
            f"✅ Ваш маршрут сохранен!\n\n"
            f"📍 Маршрут: {driver.start_point} → {driver.end_point}\n"
            f"🔍 Ищем пассажиров...",
            reply_markup=get_cancel_keyboard()
        )
    except Exception as e:
        session.rollback()
        await update.message.reply_text(f"❌ Произошла ошибка при сохранении данных:\n{e}")
    finally:
        session.close()
        context.user_data.pop('driver_start', None)

    return States.SELECTING_ROLE