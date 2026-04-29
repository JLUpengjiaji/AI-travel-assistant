from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    destination = Column(String(100), nullable=False)
    days = Column(Integer, nullable=False)
    budget = Column(Float, nullable=False)
    preferences = Column(Text, nullable=True)
    transportation = Column(String(50), nullable=False)
    total_cost = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    daily_itineraries = relationship("DailyItinerary", back_populates="trip", cascade="all, delete-orphan")


class DailyItinerary(Base):
    __tablename__ = "daily_itineraries"

    id = Column(Integer, primary_key=True, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False)
    day_number = Column(Integer, nullable=False)
    date = Column(String(50), nullable=True)

    trip = relationship("Trip", back_populates="daily_itineraries")
    activities = relationship("Activity", back_populates="daily_itinerary", cascade="all, delete-orphan")


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    daily_itinerary_id = Column(Integer, ForeignKey("daily_itineraries.id", ondelete="CASCADE"), nullable=False)
    type = Column(String(50), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    location = Column(String(200), nullable=True)
    start_time = Column(String(20), nullable=True)
    end_time = Column(String(20), nullable=True)
    duration = Column(String(50), nullable=True)
    cost = Column(Float, default=0.0)
    notes = Column(Text, nullable=True)
    transportation = Column(String(100), nullable=True)
    transport_cost = Column(Float, default=0.0)
    order = Column(Integer, default=0)

    daily_itinerary = relationship("DailyItinerary", back_populates="activities")
