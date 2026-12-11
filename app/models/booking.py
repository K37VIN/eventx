from datetime import datetime,timezone

from sqlalchemy import Column,String,Integer,DateTime,ForeignKey
from app.database import Base

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer,primary_key=True,index=True)

    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)

    total_amount = Column(Integer,nullable=False)

    status = Column(String(10),nullable=False)

    created_at = Column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc))

    