import asyncio
from database import db
from models import Match, Driver, Passenger

_app = None


def set_application(app):
    """Устанавливает экземпляр приложения Telegram Bot"""
    global _app
    _app = app
    print("[INFO] Application установлен в matching.py")


async def send_match_notification(chat_id, message_text, match_id=None):
    """Отправка уведомления пользователю"""
    if not _app:
        print(f"[ERROR] ❌ Application не установлен! Не могу отправить сообщение пользователю {chat_id}")
        return False

    try:
        print(f"[DEBUG] 🚀 Попытка отправить сообщение пользователю {chat_id}")
        print(f"[DEBUG] 📝 Текст: {message_text}")

        # ✅ Проверяем, что chat_id корректный
        if not chat_id:
            print(f"[ERROR] ❌ Пустой chat_id!")
            return False

        # ✅ Отправляем сообщение
        result = await _app.bot.send_message(chat_id=chat_id, text=message_text)
        print(f"[OK] ✅ Уведомление отправлено пользователю {chat_id} (match_id={match_id})")
        return True

    except Exception as e:
        print(f"[ERROR] ❌ Ошибка при отправке уведомления пользователю {chat_id}: {e}")
        return False


async def find_matches_for_driver(driver_id: int):
    """Поиск совпадений для водителя по ID"""
    print(f"[DEBUG] 🔍 ЗАПУСК ПОИСКА ДЛЯ ВОДИТЕЛЯ {driver_id}")
    await asyncio.sleep(0.5)

    session = db.get_session()
    try:
        driver = session.query(Driver).get(driver_id)
        if not driver:
            print(f"[ERROR] Водитель с ID {driver_id} не найден")
            return

        print(
            f"[DEBUG] Водитель найден: ID={driver.id}, ChatID={driver.chat_id}, статус='{driver.status}', маршрут: {driver.start_point} → {driver.end_point}")

        if driver.status != "active":
            print(f"[INFO] Водитель {driver_id} не активен, пропуск поиска")
            return

        print(f"[MATCH] 🔍 Поиск пассажиров для водителя {driver.id}: {driver.start_point} → {driver.end_point}")

        # ✅ Более гибкий поиск
        passengers = session.query(Passenger).filter(
            Passenger.start_point.ilike(f"%{driver.start_point}%"),
            Passenger.end_point.ilike(f"%{driver.end_point}%"),
            Passenger.status == "active"
        ).all()

        print(f"[MATCH] Найдено подходящих пассажиров: {len(passengers)}")

        if not passengers:
            print(f"[INFO] ❌ Для водителя {driver.id} пассажиры не найдены")
            # ❌ УБРАНО сообщение о завершении поиска
            return

        matches_created = 0
        for passenger in passengers:
            # ✅ Проверяем, нет ли уже существующего матча
            existing_match = session.query(Match).filter_by(
                driver_id=driver.id,
                passenger_id=passenger.id
            ).first()

            if existing_match:
                print(f"[INFO] Матч уже существует между водителем {driver.id} и пассажиром {passenger.id}")
                continue

            match = Match(driver_id=driver.id, passenger_id=passenger.id, status="accepted")
            session.add(match)

            # ✅ Уведомления с проверкой отправки
            driver_notification_sent = await send_match_notification(
                driver.chat_id,
                f"✅ Найден пассажир!\n\n"
                f"📍 Маршрут: {passenger.start_point} → {passenger.end_point}\n"
                f"👤 Username: @{passenger.username if passenger.username else 'не указан'}\n\n"
                f"Свяжитесь с пассажиром для уточнения деталей поездки."
            )

            passenger_notification_sent = await send_match_notification(
                passenger.chat_id,
                f"✅ Найден водитель!\n\n"
                f"📍 Маршрут: {driver.start_point} → {driver.end_point}\n"
                f"🚗 Username: @{driver.username if driver.username else 'не указан'}\n\n"
                f"Свяжитесь с водителем для уточнения деталей поездки."
            )

            if driver_notification_sent and passenger_notification_sent:
                driver.status = "matched"
                passenger.status = "matched"
                matches_created += 1
                print(f"[SUCCESS] 🎉 Создан матч между водителем {driver.id} и пассажиром {passenger.id}")
            else:
                print(f"[ERROR] ❌ Не удалось отправить уведомления, матч не создан")

        session.commit()
        print(f"[SUMMARY] Для водителя {driver.id} создано матчей: {matches_created}")

    except Exception as e:
        session.rollback()
        print(f"[ERROR] Ошибка поиска совпадений для водителя {driver_id}: {e}")
    finally:
        session.close()


async def find_matches_for_passenger(passenger_id: int):
    """Поиск совпадений для пассажира по ID"""
    print(f"[DEBUG] 🔍 ЗАПУСК ПОИСКА ДЛЯ ПАССАЖИРА {passenger_id}")
    await asyncio.sleep(0.5)

    session = db.get_session()
    try:
        passenger = session.query(Passenger).get(passenger_id)
        if not passenger:
            print(f"[ERROR] Пассажир с ID {passenger_id} не найден")
            return

        print(
            f"[DEBUG] Пассажир найден: ID={passenger.id}, ChatID={passenger.chat_id}, статус='{passenger.status}', маршрут: {passenger.start_point} → {passenger.end_point}")

        if passenger.status != "active":
            print(f"[INFO] Пассажир {passenger_id} не активен, пропуск поиска")
            return

        print(
            f"[MATCH] 🔍 Поиск водителей для пассажира {passenger.id}: {passenger.start_point} → {passenger.end_point}")

        # ✅ Более гибкий поиск
        drivers = session.query(Driver).filter(
            Driver.start_point.ilike(f"%{passenger.start_point}%"),
            Driver.end_point.ilike(f"%{passenger.end_point}%"),
            Driver.status == "active"
        ).all()

        print(f"[MATCH] Найдено подходящих водителей: {len(drivers)}")

        if not drivers:
            print(f"[INFO] ❌ Для пассажира {passenger.id} водители не найдены")
            # ❌ УБРАНО сообщение о завершении поиска
            return

        matches_created = 0
        for driver in drivers:
            # ✅ Проверяем, нет ли уже существующего матча
            existing_match = session.query(Match).filter_by(
                driver_id=driver.id,
                passenger_id=passenger.id
            ).first()

            if existing_match:
                print(f"[INFO] Матч уже существует между водителем {driver.id} и пассажиром {passenger.id}")
                continue

            match = Match(driver_id=driver.id, passenger_id=passenger.id, status="accepted")
            session.add(match)

            # ✅ Уведомления с проверкой отправки
            passenger_notification_sent = await send_match_notification(
                passenger.chat_id,
                f"✅ Найден водитель!\n\n"
                f"📍 Маршрут: {driver.start_point} → {driver.end_point}\n"
                f"🚗 Username: @{driver.username if driver.username else 'не указан'}\n\n"
                f"Свяжитесь с водителем для уточнения деталей поездки."
            )

            driver_notification_sent = await send_match_notification(
                driver.chat_id,
                f"✅ Найден пассажир!\n\n"
                f"📍 Маршрут: {passenger.start_point} → {passenger.end_point}\n"
                f"👤 Username: @{passenger.username if passenger.username else 'не указан'}\n\n"
                f"Свяжитесь с пассажиром для уточнения деталей поездки."
            )

            if passenger_notification_sent and driver_notification_sent:
                driver.status = "matched"
                passenger.status = "matched"
                matches_created += 1
                print(f"[SUCCESS] 🎉 Создан матч между водителем {driver.id} и пассажиром {passenger.id}")
            else:
                print(f"[ERROR] ❌ Не удалось отправить уведомления, матч не создан")

        session.commit()
        print(f"[SUMMARY] Для пассажира {passenger.id} создано матчей: {matches_created}")

    except Exception as e:
        session.rollback()
        print(f"[ERROR] Ошибка поиска совпадений для пассажира {passenger_id}: {e}")
    finally:
        session.close()