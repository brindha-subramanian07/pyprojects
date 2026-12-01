from pydantic import BaseModel, Field


# Chat Request Model
class ChatRequest(BaseModel):
    session_id: str
    message: str


# Chat Response Model
class ChatResponse(BaseModel):
    reply: str
    history: list


# Student Input Model
class StudentIn(BaseModel):
    name: str
    department: str
    marks: float = Field(ge=0, le=100)