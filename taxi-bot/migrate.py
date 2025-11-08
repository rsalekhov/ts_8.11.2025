from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from config import Config

engine = create_engine(Config.DATABASE_URL)

with engine.connect() as conn:
    try:
        conn.execute(text("ALTER TABLE drivers ADD COLUMN chat_id INTEGER;"))
        print("Колонка chat_id добавлена в drivers")
    except OperationalError:
        print("Колонка chat_id уже есть в drivers")

    try:
        conn.execute(text("ALTER TABLE passengers ADD COLUMN chat_id INTEGER;"))
        print("Колонка chat_id добавлена в passengers")
    except OperationalError:
        print("Колонка chat_id уже есть в passengers")
