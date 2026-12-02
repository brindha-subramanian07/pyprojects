
from pydantic import BaseModel, ConfigDict
from datetime import datetime


# Student input schema
class StudentCreate(BaseModel):
    name: str
    age: int
    department: str


# Student update schema
class StudentUpdate(BaseModel):
    name: str
    age: int
    department: str


# Student response schema
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    department: str

    model_config = ConfigDict(from_attributes=True)


# Message input schema
class MessageCreate(BaseModel):
    user_message: str
    bot_reply: str


# Message response schema
class MessageResponse(BaseModel):
    id: int
    user_message: str
    bot_reply: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
