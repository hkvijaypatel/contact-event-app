from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Guest(Base):
    __tablename__ = "guests"
    guest_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String)
    last_name = Column(String)
    email = Column(String, unique=True, index=True)
    phone_number = Column(String)
    address = Column(String)
    company_name = Column(String)
    title = Column(String)
    karyakar_assigned = Column(String)
    poc = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    events = relationship('EventGuest', back_populates='guest')

class Event(Base):
    __tablename__ = 'events'
    event_id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String)
    event_description = Column(String)
    event_date = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    guests = relationship('EventGuest', back_populates='event')

class EventGuest(Base):
    __tablename__ = 'event_guests'
    id = Column(Integer, primary_key=True, index=True)
    guest_id = Column(Integer, ForeignKey('guests.guest_id'))
    event_id = Column(Integer, ForeignKey('events.event_id'))
    status = Column(String, default='invited')

    guest = relationship('Guest', back_populates='events')
    event = relationship('Event', back_populates='guests')
