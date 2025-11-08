from database import db
from models import Driver, Passenger
from utils.matching import find_matches_for_driver, find_matches_for_passenger

session = db.get_session()

# Найдем последнего водителя и пассажира
last_driver = session.query(Driver).order_by(Driver.id.desc()).first()
last_passenger = session.query(Passenger).order_by(Passenger.id.desc()).first()

print(f"Последний водитель: {last_driver.start_point} → {last_driver.end_point}")
print(f"Последний пассажир: {last_passenger.start_point} → {last_passenger.end_point}")

# Проверим совпадение маршрутов
if last_driver and last_passenger:
    routes_match = (last_driver.start_point == last_passenger.start_point and 
                   last_driver.end_point == last_passenger.end_point)
    print(f"Маршруты совпадают: {routes_match}")
    
    # Запустим поиск совпадений
    print("Поиск совпадений для водителя...")
    matches_driver = find_matches_for_driver(last_driver.id)
    print(f"Найдено совпадений для водителя: {len(matches_driver)}")
    
    print("Поиск совпадений для пассажира...")
    matches_passenger = find_matches_for_passenger(last_passenger.id)
    print(f"Найдено совпадений для пассажира: {len(matches_passenger)}")

session.close()
