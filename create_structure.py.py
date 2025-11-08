import os


def create_project_structure():
    base_dir = "taxi-bot"

    # Создаем основную папку если ее нет
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
        print(f"📁 Создана папка: {base_dir}")

    # Структура папок и файлов
    structure = {
        "": [".env", "config.py", "database.py", "models.py", "main.py"],
        "handlers": ["__init__.py", "start.py", "driver.py", "passenger.py", "common.py"],
        "keyboards": ["__init__.py", "main_menu.py", "inline.py"],
        "utils": ["__init__.py", "states.py", "matching.py", "helpers.py"]
    }

    # Создаем папки и файлы
    for folder, files in structure.items():
        folder_path = os.path.join(base_dir, folder) if folder else base_dir

        # Создаем папку если она не корневая и не существует
        if folder and not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f"📁 Создана папка: {folder_path}")

        for file in files:
            file_path = os.path.join(folder_path, file)

            # Создаем файл с базовым содержимым
            with open(file_path, 'w', encoding='utf-8') as f:
                if file == ".env":
                    f.write("""BOT_TOKEN=your_bot_token_here
DATABASE_URL=sqlite:///taxi_bot.db
ADMIN_ID=your_telegram_id
""")
                elif file == "__init__.py":
                    f.write("# This file makes the directory a Python package\n")
                elif file == "config.py":
                    f.write("""import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BOT_TOKEN = os.getenv('BOT_TOKEN')
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///taxi_bot.db')

    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN не установлен в .env файле")
""")
                elif file == "models.py":
                    f.write("""from sqlalchemy import create_engine, Column, Integer, String, BigInteger, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

Base = declarative_base()

class Driver(Base):
    __tablename__ = 'drivers'

    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, nullable=False, unique=True)
    username = Column(String(100))
    start_point = Column(String(500), nullable=False)
    end_point = Column(String(500), nullable=False)
    status = Column(String(20), default='active')
    created_at = Column(DateTime, default=datetime.now)

class Passenger(Base):
    __tablename__ = 'passengers'

    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, nullable=False, unique=True)
    username = Column(String(100))
    start_point = Column(String(500), nullable=False)
    end_point = Column(String(500), nullable=False)
    status = Column(String(20), default='active')
    created_at = Column(DateTime, default=datetime.now)

class Match(Base):
    __tablename__ = 'matches'

    id = Column(Integer, primary_key=True)
    driver_id = Column(Integer, ForeignKey('drivers.id'))
    passenger_id = Column(Integer, ForeignKey('passengers.id'))
    status = Column(String(20), default='proposed')
    created_at = Column(DateTime, default=datetime.now)
""")

            print(f"📄 Создан файл: {file_path}")

    print(f"\\n✅ Структура проекта успешно создана!")
    print("📝 Не забудьте:")
    print("   1. Заполнить BOT_TOKEN в файле .env")
    print("   2. Установить зависимости: pip install python-telegram-bot sqlalchemy python-dotenv")
    print("   3. Запустить бота: python main.py")


if __name__ == "__main__":
    create_project_structure()