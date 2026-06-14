from typing import Optional, List, Any
from pydantic import BaseModel, EmailStr
from datetime import date, datetime

class UserBase(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    dob: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class User(UserBase):
    user_id: int
    created_at: Optional[datetime] = None 
    dob: Optional[Any] = None # Relaxing to Any to handle date/str/None

    class Config:
        from_attributes = True
        arbitrary_types_allowed = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[str] = None

class GoogleVerifyRequest(BaseModel):
    token: str

# JOURNAL SCHEMAS
class JournalBase(BaseModel):
    journal_text: str

class JournalCreate(JournalBase):
    pass

class Journal(JournalBase):
    entry_id: int
    user_id: int
    datetime: datetime
    sentiment_score: Optional[float] = None
    emotion_label: Optional[str] = None
    keywords: Optional[str] = None
    ai_recommendation: Optional[str] = None

    class Config:
        from_attributes = True

class JournalWithAnalysis(Journal):
    # Backward compatibility for frontend which expects a list
    # We can parse the ai_recommendation text into a list in the UI or here
    pass

# CHAT SCHEMAS
class ChatMessageBase(BaseModel):
    message_text: str
    sender: str # "user" or "ai"

class ChatMessageCreate(ChatMessageBase):
    pass

class ChatMessage(ChatMessageBase):
    message_id: int
    session_id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class ChatSessionBase(BaseModel):
    pass

class ChatSessionCreate(ChatSessionBase):
    user_id: int

class ChatSession(ChatSessionBase):
    session_id: int
    user_id: int
    start_time: datetime
    end_time: Optional[datetime] = None
    messages: List[ChatMessage] = []

    class Config:
        from_attributes = True

