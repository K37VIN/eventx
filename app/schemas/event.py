from pydantic import BaseModel,Field,ConfigDict
from datetime import datetime



class EventCreate(BaseModel):
    title:str = Field(min_length=3,max_length=150)

    description:str | None = None

    venue_name:str = Field(max_length=150)

    venue_address:str = Field(max_length=255)

    event_date: datetime


class EventUpdate(BaseModel):

    title: str | None = Field(default=None, min_length=3, max_length=150)

    description: str | None = None

    venue_name: str | None = Field(default=None, max_length=150)

    venue_address: str | None = Field(default=None, max_length=255)

    event_date: datetime | None = None

    is_active: bool | None = None


class EventResponse(BaseModel):

    id: int

    organizer_id: int

    title: str

    description: str | None

    venue_name: str

    venue_address: str

    event_date: datetime

    is_active: bool

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
