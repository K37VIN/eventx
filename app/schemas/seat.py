from pydantic import BaseModel,Field,ConfigDict


class SeatCreate(BaseModel):
    seat_number:str = Field(min_length=1,max_length=20)
    ticket_type_id:int = Field(gt=0)

class SeatResponse(BaseModel):
    id: int
    event_id: int
    ticket_type_id: int
    seat_number: str
    status: str


    model_config=ConfigDict(from_attributes=True)

    