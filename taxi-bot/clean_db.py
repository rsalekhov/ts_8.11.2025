from database import db
from models import Match, Driver, Passenger


def clean_database():
    session = db.get_session()

    print("=== ОЧИСТКА БАЗЫ ДАННЫХ ===")

    # Удаляем все матчи
    matches_count = session.query(Match).delete()
    print(f"Удалено матчей: {matches_count}")

    # Сбрасываем статусы водителей и пассажиров
    drivers_updated = session.query(Driver).update({"status": "active"})
    passengers_updated = session.query(Passenger).update({"status": "active"})

    print(f"Обновлено водителей: {drivers_updated}")
    print(f"Обновлено пассажиров: {passengers_updated}")

    session.commit()
    session.close()
    print("✅ База данных очищена!")


if __name__ == "__main__":
    clean_database()