from .database import Base
from sqlalchemy import Column, Integer, String, Text, DateTime #type:ignore
from datetime import datetime

class ChatHistory(Base):
    __tablename__ = "chat_history"
    
    id = Column(Integer, primary_key=True, index=True)
    sender = Column(String)   # 'user' or 'ai'
    message = Column(Text)
    language = Column(String, default="english")
    created_at = Column(DateTime, default=datetime.utcnow)