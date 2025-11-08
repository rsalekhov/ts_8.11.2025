from database import db
from models import Driver, Passenger, Match

session = db.get_session()

print("=== DRIVERS ===")
drivers = session.query(Driver).all()
for driver in drivers:
    print(f"ID: {driver.id}, User: {driver.user_id}, Route: {driver.start_point} to {driver.end_point}, Status: {driver.status}")

print("\n=== PASSENGERS ===")
passengers = session.query(Passenger).all()
for passenger in passengers:
    print(f"ID: {passenger.id}, User: {passenger.user_id}, Route: {passenger.start_point} to {passenger.end_point}, Status: {passenger.status}")

print("\n=== MATCHES ===")
matches = session.query(Match).all()
for match in matches:
    print(f"Match ID: {match.id}, Driver: {match.driver_id}, Passenger: {match.passenger_id}, Status: {match.status}")

session.close()
