
from datetime import datetime, timezone

from sqlalchemy import Column,Integer,String,DateTime,ForeignKey


from app.database import Base


class Ticket(Base):

    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)

    booking_id = Column(
        Integer,
        ForeignKey("bookings.id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    seat_id = Column(
        Integer,
        ForeignKey("seats.id"),
        nullable=False,
        unique=True
    )

    ticket_code = Column(
        String(100),
        unique=True,
        nullable=False
    )

    status = Column(
        String(20),
        default="valid",
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
