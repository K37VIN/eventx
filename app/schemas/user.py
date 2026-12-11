from pydantic import BaseModel,EmailStr,Field,ConfigDict
from datetime import datetime



class UserCreate(BaseModel):
    username:str = Field(min_length=3,max_length=10)
    email:EmailStr
    password:str = Field(min_length=8,max_length=10)






class UserResponse(BaseModel):
    id:str
    username: str
    email: EmailStr
    password: str
    role: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

