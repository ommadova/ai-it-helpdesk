from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text

from .database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)

    category = Column(String(50), nullable=True)
    priority = Column(String(20), nullable=True)

    status = Column(String(30), default="Open")

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

class TicketActivity(Base):
    __tablename__ = "ticket_activities"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, nullable=False)
    action = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class TicketRecommendation(Base):
    __tablename__ = "ticket_recommendations"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, nullable=False)

    recommendation = Column(Text, nullable=False)
    sources = Column(Text, nullable=True)

    review_status = Column(String(20), default="Pending")
    edited_recommendation = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)