from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

class BookingCreate(BaseModel):
    seat_ids:list[int] = Field(min_length=1)


class BookingResponse(BaseModel):
    id:int
    user_id:int
    total_amount:int
    status:str
    created_at:datetime


    model_config = ConfigDict(from_attributes=True)

    


