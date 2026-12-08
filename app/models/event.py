from sqlalchemy import Column,Text,Integer,String,DateTime,Boolean,ForeignKey
from datetime import datetime,timezone
from app.database import Base


class Event(Base):
    __tablename__="events"

    id = Column(Integer,primary_key=True,index=True)

    organizer_id = Column(Integer,ForeignKey("users.id"),nullable=False)

    title = Column(String(150), nullable=False)

    description = Column(Text, nullable=True)

    venue_name = Column(String(150), nullable=False)

    venue_address = Column(String(255), nullable=False)

    event_date = Column(DateTime(timezone=True),nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

