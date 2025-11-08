from database import db
from models import Driver, Passenger, Match

session = db.get_session()

print("=== ВОДИТЕЛИ ===")
drivers = session.query(Driver).all()
for driver in drivers:
    print(f"ID: {driver.id}, User: {driver.user_id}, Маршрут: {driver.start_point} → {driver.end_point}, Статус: {driver.status}")

print("\n=== ПАССАЖИРЫ ===")
passengers = session.query(Passenger).all()
for passenger in passengers:
    print(f"ID: {passenger.id}, User: {passenger.user_id}, Маршрут: {passenger.start_point} → {passenger.end_point}, Статус: {passenger.status}")

print("\n=== СОВПАДЕНИЯ ===")
matches = session.query(Match).all()
for match in matches:
    print(f"Match ID: {match.id}, Driver: {match.driver_id}, Passenger: {match.passenger_id}, Статус: {match.status}")

session.close()
