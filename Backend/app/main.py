from fastapi import FastAPI, Depends #type:ignore
from fastapi.middleware.cors import CORSMiddleware #type:ignore
from sqlalchemy.orm import Session #type:ignore
from . import models
from .database import engine, SessionLocal
from .chatbot import ChatbotService
from .schemas import ChatMessage, ChatResponse  # Added ChatResponse import

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage, db: Session = Depends(get_db)):
    chatbot = ChatbotService(db)
    return await chatbot.process_message(message)

@app.get("/chat/history", response_model=list[ChatResponse])
async def get_chat_history(db: Session = Depends(get_db)):
    history = db.query(models.ChatHistory).order_by(models.ChatHistory.created_at).all()
    return [
        ChatResponse(
            id=item.id,
            sender=item.sender,
            text=item.message,
            language=item.language,
            created_at=item.created_at
        )
        for item in history
    ]

@app.get("/")
async def root():
    return {"message": "Ekisuba AI Backend is running!"}