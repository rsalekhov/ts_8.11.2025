from telegram import Update
from telegram.ext import ContextTypes
from utils.states import States
from database import db
from models import Passenger
from utils.matching import find_matches_for_passenger
from keyboards.main_menu import get_cancel_keyboard
import asyncio


async def passenger_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    await update.message.reply_text(
        "👤 Отлично! Вы выбрали роль пассажира.\n\n"
        "Введите начальную точку вашего маршрута:",
        reply_markup=get_cancel_keyboard()
    )
    return States.PASSENGER_ENTER_START


async def passenger_enter_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    context.user_data['passenger_start'] = update.message.text.strip().lower()
    await update.message.reply_text(
        "Начальная точка сохранена.\n\n"
        "Теперь введите конечную точку маршрута:"
    )
    return States.PASSENGER_ENTER_END


async def passenger_enter_end(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    end_point = update.message.text.strip().lower()
    user = update.message.from_user
    session = db.get_session()

    try:
        passenger = session.query(Passenger).filter(Passenger.user_id == user.id).first()
        if not passenger:
            passenger = Passenger(
                user_id=user.id,
                chat_id=update.message.chat_id,
                username=user.username,
                start_point=context.user_data['passenger_start'],
                end_point=end_point,
                status='active'
            )
            session.add(passenger)
        else:
            passenger.start_point = context.user_data['passenger_start']
            passenger.end_point = end_point
            passenger.status = 'active'

        session.commit()  # ✅ Коммит перед поиском

        print(
            f"[PASSENGER] ✅ Пассажир сохранен: ID={passenger.id}, ChatID={passenger.chat_id}, Маршрут: {passenger.start_point}→{passenger.end_point}")

        # ✅ Даем время БД обновиться, затем ищем совпадения
        await asyncio.sleep(0.5)
        await find_matches_for_passenger(passenger.id)  # Теперь с await

        await update.message.reply_text(
            f"✅ Ваш маршрут сохранен!\n\n"
            f"📍 Маршрут: {passenger.start_point} → {passenger.end_point}\n"
            f"🔍 Ищем водителей...",
            reply_markup=get_cancel_keyboard()
        )
    except Exception as e:
        session.rollback()
        await update.message.reply_text(f"❌ Произошла ошибка при сохранении данных:\n{e}")
    finally:
        session.close()
        context.user_data.pop('passenger_start', None)

    return States.SELECTING_ROLE