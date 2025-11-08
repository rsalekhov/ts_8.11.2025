import sys
sys.stdout.reconfigure(encoding='utf-8')  # UTF-8 для Bash

from database import db
from models import Driver, Passenger

session = db.get_session()

print("=== ВОЗМОЖНЫЕ СОВПАДЕНИЯ ===")
for d in session.query(Driver).all():
    for p in session.query(Passenger).all():
        if (
            d.start_point.lower() == p.start_point.lower() and
            d.end_point.lower() == p.end_point.lower() and
            d.user_id != p.user_id
        ):
            print(f"Driver {d.user_id} <-> Passenger {p.user_id} ({d.start_point} -> {d.end_point})")

session.close()
