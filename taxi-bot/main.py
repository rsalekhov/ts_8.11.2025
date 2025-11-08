import logging
import sys
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ConversationHandler, CallbackQueryHandler
from telegram import Update
from telegram.ext import ContextTypes

from config import Config
from database import db
from utils.states import States
from models import Match, Driver, Passenger

# Импорт обработчиков
from handlers.start import start
from handlers.common import cancel, help_command
from handlers.driver import driver_start, driver_enter_start, driver_enter_end
from handlers.passenger import passenger_start, passenger_enter_start, passenger_enter_end

# ⚡ Настройка UTF-8 для Windows / Git Bash
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def handle_match_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик нажатий на кнопки принятия/отклонения"""
    query = update.callback_query
    await query.answer()

    data = query.data
    action, match_id = data.split('_')
    match_id = int(match_id)

    session = db.get_session()
    try:
        match = session.query(Match).filter(Match.id == match_id).first()
        if not match:
            await query.edit_message_text("❌ Совпадение не найдено")
            return

        if action == 'accept':
            match.status = 'accepted'
            match.driver.status = 'matched'
            match.passenger.status = 'matched'
            session.commit()

            await query.edit_message_text(
                f"✅ Вы приняли заказ!\n\n"
                f"Свяжитесь с @{match.passenger.username if match.passenger.username else 'пассажиром'} "
                f"для уточнения деталей."
            )
        elif action == 'reject':
            match.status = 'canceled'
            match.driver.status = 'active'
            match.passenger.status = 'active'
            session.commit()
            await query.edit_message_text("❌ Вы отклонили заказ")

    except Exception as e:
        session.rollback()
        await query.edit_message_text("❌ Произошла ошибка")
        logger.error(f"Error handling match callback: {e}")
    finally:
        session.close()


def main():
    # Создаем таблицы в БД
    db.create_tables()
    logger.info("Таблицы базы данных созданы")

    # Создаем приложение
    application = Application.builder().token(Config.BOT_TOKEN).build()

    # ✅ ПЕРЕДАЕМ APPLICATION В MATCHING ДЛЯ ОТПРАВКИ УВЕДОМЛЕНИЙ
    from utils.matching import set_application
    set_application(application)
    logger.info("[MAIN] Application установлен для модуля matching")

    # ConversationHandler для основного потока
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            States.SELECTING_ROLE: [
                MessageHandler(filters.Regex('^🚗 Я водитель$'), driver_start),
                MessageHandler(filters.Regex('^👤 Я пассажир$'), passenger_start),
            ],
            States.DRIVER_ENTER_START: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, driver_enter_start)
            ],
            States.DRIVER_ENTER_END: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, driver_enter_end)
            ],
            States.PASSENGER_ENTER_START: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, passenger_enter_start)
            ],
            States.PASSENGER_ENTER_END: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, passenger_enter_end)
            ],
        },
        fallbacks=[
            CommandHandler('cancel', cancel),
            CommandHandler('help', help_command),
            MessageHandler(filters.Regex('^❌ Отменить$'), cancel)
        ]
    )

    # Добавляем обработчики
    application.add_handler(conv_handler)
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(handle_match_callback))

    # Запускаем бота
    logger.info("Бот запущен")
    application.run_polling()


if __name__ == '__main__':
    main()