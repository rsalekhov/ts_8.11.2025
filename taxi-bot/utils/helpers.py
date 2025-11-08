from database import db

def get_user_session():
    return db.get_session()

def cleanup_user_data(user_id):
    """Очистка данных пользователя при отмене"""
    session = get_user_session()
    try:
        # Удаляем активные заявки пользователя
        session.query(Driver).filter(Driver.user_id == user_id).delete()
        session.query(Passenger).filter(Passenger.user_id == user_id).delete()
        session.commit()
    except Exception as e:
        session.rollback()
        print(f"Error cleaning up user data: {e}")
    finally:
        session.close()