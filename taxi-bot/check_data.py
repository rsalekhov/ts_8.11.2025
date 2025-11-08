from database import db
from models import Driver, Passenger, Match

session = db.get_session()

print("=== VSE PASSAGIRY ===")
passengers = session.query(Passenger).all()
for p in passengers:
    print(f"ID: {p.id}, UserID: {p.user_id}, Username: @{p.username}")
    print(f"  Marshrut: '{p.start_point}' -> '{p.end_point}'")
    print(f"  Status: {p.status}, ChatID: {p.chat_id}")
    print()

print("=== VSE VODITELI ===")
drivers = session.query(Driver).all()
for d in drivers:
    print(f"ID: {d.id}, UserID: {d.user_id}, Username: @{d.username}")
    print(f"  Marshrut: '{d.start_point}' -> '{d.end_point}'")
    print(f"  Status: {d.status}, ChatID: {d.chat_id}")
    print()

session.close()
