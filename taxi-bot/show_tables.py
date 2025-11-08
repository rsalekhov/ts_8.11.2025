from database import db
from models import Driver, Passenger, Match

session = db.get_session()

print("=== ВОДИТЕЛИ ===")
for d in session.query(Driver).all():
    print(f"Водитель {d.id}: {d.start_point} -> {d.end_point} | статус: {d.status}")

print("\n=== ПАССАЖИРЫ ===")  
for p in session.query(Passenger).all():
    print(f"Пассажир {p.id}: {p.start_point} -> {p.end_point} | статус: {p.status}")

print("\n=== СОВПАДЕНИЯ ===")
for m in session.query(Match).all():
    print(f"Матч {m.id}: водитель {m.driver_id} + пассажир {m.passenger_id}")

session.close()
