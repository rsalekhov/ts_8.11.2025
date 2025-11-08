from database import db
from models import Driver, Passenger, Match

session = db.get_session()

# Удаляем все записи
session.query(Match).delete()
session.query(Driver).delete()
session.query(Passenger).delete()
session.commit()

print("База данных очищена")
session.close()
