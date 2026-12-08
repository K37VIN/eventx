from sqlalchemy import Column,String,Integer,Boolean,DateTime
from app.database import Base
from datetime import datetime,timezone

class User(Base):
    __tablename__="users"

    id = Column(Integer,primary_key=True,index=True)
    username = Column(String,nullable=False)
    email=Column(String(100), unique=True)
    hashed_password=Column(String,nullable=False)
    role=Column(String,default="customer")
    created_at=Column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc))


