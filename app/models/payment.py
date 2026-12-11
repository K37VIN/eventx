from sqlalchemy import Column,Integer,String,ForeignKey,DateTime
from datetime import datetime,timezone
from app.database import Base



class Payment(Base):
    __tablename__="payments"

    id = Column(Integer,primary_key=True,index=True)

    booking_id = Column(Integer,ForeignKey("bookings.id"),nullable=False)

    razorpay_order_id = Column(String,nullable=False)

    razorpay_payment_id = Column(String,nullable=True)

    amount = Column(Integer,nullable = True)

    status = Column(String(20),default="created",nullable=False)

    created_at = Column(DateTime(timezone=True),default = lambda: datetime.now(timezone.utc))

    

