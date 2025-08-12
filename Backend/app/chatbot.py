import os
from openai import AzureOpenAI#type:ignore
from dotenv import load_dotenv#type:ignore
from sqlalchemy.orm import Session #type:ignore
from .models import ChatHistory
from .schemas import ChatMessage, ChatResponse

load_dotenv()

class ChatbotService:
    def __init__(self, db: Session):
        self.db = db
        # Initialize Azure OpenAI client
        self.client = AzureOpenAI(
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_key=os.getenv("AZURE_OPENAI_KEY"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION")
        )
    
    async def get_gpt_response(self, message: str):
        try:
            response = self.client.chat.completions.create(
                model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
                messages=[{"role": "user", "content": message}],
               
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error getting AI response: {str(e)}"
    
    async def process_message(self, chat_message: ChatMessage):
        # Save user message
        db_message = ChatHistory(
            sender=chat_message.sender,
            message=chat_message.text,
            language=chat_message.language
        )
        self.db.add(db_message)
        self.db.commit()
        self.db.refresh(db_message)
        
        # Get AI response
        ai_response = await self.get_gpt_response(chat_message.text)
        
        # Save AI response
        db_response = ChatHistory(
            sender="ai",
            message=ai_response,
            language=chat_message.language
        )
        self.db.add(db_response)
        self.db.commit()
        self.db.refresh(db_response)
        
        return ChatResponse(
            id=db_response.id,
            sender=db_response.sender,
            text=db_response.message,
            language=db_response.language,
            created_at=db_response.created_at
        )