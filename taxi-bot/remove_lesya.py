from database import db
from models import Passenger

session = db.get_session()

# Находим пассажира с username @lesya_sevr
passenger = session.query(Passenger).filter(Passenger.username == 'lesya_sevr').first()
if passenger:
    print(f"Удаляем пассажира: @{passenger.username}, маршрут: {passenger.start_point}→{passenger.end_point}")
    session.delete(passenger)
    session.commit()
    print("✅ Пассажир удален")
else:
    print("❌ Пассажир @lesya_sevr не найден")

session.close()
