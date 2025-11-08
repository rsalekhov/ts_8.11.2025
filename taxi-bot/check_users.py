import sys
sys.stdout.reconfigure(encoding='utf-8')  # UTF-8 для Bash

from database import db
from models import Driver, Passenger

session = db.get_session()

print("=== ВОДИТЕЛИ ===")
for d in session.query(Driver).all():
    print(f"ID: {d.id}, UserID: {d.user_id}, Start: {d.start_point}, End: {d.end_point}, Status: {d.status}, ChatID: {d.chat_id}")

print("\n=== ПАССАЖИРЫ ===")
for p in session.query(Passenger).all():
    print(f"ID: {p.id}, UserID: {p.user_id}, Start: {p.start_point}, End: {p.end_point}, Status: {p.status}, ChatID: {p.chat_id}")

session.close()
