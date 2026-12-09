from sqlalchemy import Column,Integer,String,Boolean,ForeignKey,Float,Text,DateTime
from datetime import datetime,timezone
from app.database import Base

class TicketType(Base):
    __tablename__="ticket_types"

    id = Column(Integer,primary_key=True,index=True)

    event_id = Column(Integer,ForeignKey("events.id"),nullable=False)

    name = Column(String(100),nullable=False)

    price = Column(Float,nullable=False)

    description = Column(Text,nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
