from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, unique=True, nullable=False)
    chat_id = Column(Integer, nullable=False)   # для уведомлений
    username = Column(String)
    start_point = Column(String)
    end_point = Column(String)
    status = Column(String, default='active')

    matches = relationship("Match", back_populates="driver")


class Passenger(Base):
    __tablename__ = "passengers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, unique=True, nullable=False)
    chat_id = Column(Integer, nullable=False)   # для уведомлений
    username = Column(String)
    start_point = Column(String)
    end_point = Column(String)
    status = Column(String, default='active')

    matches = relationship("Match", back_populates="passenger")


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer, ForeignKey("drivers.id"))
    passenger_id = Column(Integer, ForeignKey("passengers.id"))
    status = Column(String, default='proposed')  # proposed, accepted, canceled

    driver = relationship("Driver", back_populates="matches")
    passenger = relationship("Passenger", back_populates="matches")
