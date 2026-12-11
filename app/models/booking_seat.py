from sqlalchemy import Column,Integer,UniqueConstraint,ForeignKey
from app.database import Base



class BookingSeat(Base):
    __tablename__="booking_seats"

    id = Column(Integer,primary_key=True,index=True)
    booking_id = Column(Integer,ForeignKey("bookings.id"),nullable=False)
    seat_id = Column(Integer,ForeignKey("seats.id"),nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "seat_id",
            name="unique_booked_seat"
        )
    )