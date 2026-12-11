from pydantic import BaseModel,Field,ConfigDict





class TicketTypeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: int = Field(gt=0)
    description: str | None = None


class TicketTypeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    price: int | None = Field(default=None, gt=0)
    description: str | None = None


class TicketTypeResponse(BaseModel):
    id:int
    event_id:int
    name:str
    price:int
    description:str | None

    model_config = ConfigDict(from_attributes=True)
    