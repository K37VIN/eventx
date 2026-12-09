from sqlalchemy import Column,Integer,String,ForeignKey,UniqueConstraint
from app.database import Base


class Seat(Base):
    __tablename__="seats"

    id = Column(Integer,primary_key=True,index=True)

    event_id = Column(Integer,ForeignKey("events.id"),nullable=False)

    ticket_type_id = Column(Integer,ForeignKey("ticket_types.id"),nullable=False)

    seat_number = Column(String(10),nullable=False)

    status = Column(String,default="available",nullable=False)

    __table_args__=(
        UniqueConstraint(
            "event_id",
            "seat_number",
            name="unique_event_seat"
        ),
    )


