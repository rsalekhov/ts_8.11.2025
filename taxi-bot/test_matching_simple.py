from database import db
from models import Driver, Passenger
from utils.matching import find_matches_for_driver, find_matches_for_passenger

session = db.get_session()

# Найдем всех водителей и пассажиров
drivers = session.query(Driver).all()
passengers = session.query(Passenger).all()

print(f"Total drivers: {len(drivers)}")
print(f"Total passengers: {len(passengers)}")

for driver in drivers:
    print(f"Driver {driver.id}: {driver.start_point} to {driver.end_point}")

for passenger in passengers:
    print(f"Passenger {passenger.id}: {passenger.start_point} to {passenger.end_point}")

# Проверим совпадение маршрутов
if drivers and passengers:
    for driver in drivers:
        for passenger in passengers:
            if (driver.start_point == passenger.start_point and 
                driver.end_point == passenger.end_point):
                print(f"MATCH FOUND: Driver {driver.id} and Passenger {passenger.id}")
                print(f"  Route: {driver.start_point} to {driver.end_point}")

# Запустим поиск совпадений
print("Testing matching for drivers...")
for driver in drivers:
    matches = find_matches_for_driver(driver.id)
    if matches:
        print(f"Driver {driver.id} found {len(matches)} matches")

print("Testing matching for passengers...")
for passenger in passengers:
    matches = find_matches_for_passenger(passenger.id)
    if matches:
        print(f"Passenger {passenger.id} found {len(matches)} matches")

session.close()
