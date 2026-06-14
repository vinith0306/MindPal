from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, DateTime, Float, Text, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    dob = Column(Date)
    age = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    journals = relationship("Journal", back_populates="user")
    mood_trends = relationship("MoodTrend", back_populates="user")
    crisis_alerts = relationship("CrisisAlert", back_populates="user")

class Journal(Base):
    __tablename__ = "journals"

    entry_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    journal_text = Column(Text, nullable=False)
    mongo_id = Column(String(50), nullable=True) # Reference to MongoDB document
    datetime = Column(DateTime(timezone=True), server_default=func.now())
    sentiment_score = Column(Float) # -1.0 to 1.0
    
    # Advanced AI Fields
    emotion_label = Column(String(100)) # "Joy", "Anxious", etc.
    keywords = Column(String(255))
    ai_recommendation = Column(Text)
    
    user = relationship("User", back_populates="journals")
    nlp_logs = relationship("NLPLog", back_populates="journal")
    crisis_alert = relationship("CrisisAlert", back_populates="journal")

class MoodTrend(Base):
    __tablename__ = "mood_trends"

    trend_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    date = Column(Date, nullable=False)
    avg_sentiment = Column(Float)
    dominant_emotion = Column(String(100))

    user = relationship("User", back_populates="mood_trends")

class NLPLog(Base):
    __tablename__ = "nlp_logs"

    log_id = Column(Integer, primary_key=True, index=True)
    entry_id = Column(Integer, ForeignKey("journals.entry_id"))
    model_used = Column(String(100))
    confidence_score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    journal = relationship("Journal", back_populates="nlp_logs")

class CrisisAlert(Base):
    __tablename__ = "crisis_alerts"

    alert_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    entry_id = Column(Integer, ForeignKey("journals.entry_id"))
    severity_level = Column(String(50)) # "Low", "Medium", "High", "Critical"
    trigger_reason = Column(String(255))
    status = Column(String(50), default="Pending") # "Pending", "Resolved", "Dismissed"

    user = relationship("User", back_populates="crisis_alerts")
    journal = relationship("Journal", back_populates="crisis_alert")

class ChatSession(Base):
    __tablename__ = "chat_sessions"

    session_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    start_time = Column(DateTime(timezone=True), server_default=func.now())
    end_time = Column(DateTime(timezone=True), nullable=True)

    messages = relationship("ChatMessage", back_populates="session")

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    message_id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("chat_sessions.session_id"), nullable=False)
    sender = Column(String(50), nullable=False) # "user" or "ai"
    message_text = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    session = relationship("ChatSession", back_populates="messages")
