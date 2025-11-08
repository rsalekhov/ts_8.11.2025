from database import db
from models import Match, Driver, Passenger

session = db.get_session()

print("=== ПОЛНАЯ ОЧИСТКА БАЗЫ ===")

# Удаляем ВСЕ матчи
matches_count = session.query(Match).delete()
print(f"Удалено матчей: {matches_count}")

# Удаляем ВСЕХ пассажиров
passengers_count = session.query(Passenger).delete()
print(f"Удалено пассажиров: {passengers_count}")

# Удаляем ВСЕХ водителей  
drivers_count = session.query(Driver).delete()
print(f"Удалено водителей: {drivers_count}")

session.commit()
session.close()
print("База полностью очищена!")
