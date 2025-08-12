from pydantic import BaseModel #type:ignore
from datetime import datetime

class ChatMessage(BaseModel):
    sender: str
    text: str
    language: str = "english"

class ChatResponse(BaseModel):
    id: int
    sender: str
    text: str
    language: str
    created_at: datetime

    class Config:
        from_attributes = True  # Enables ORM mode