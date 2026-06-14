import sys
import os
import asyncio

# Ensure backend path is in sys.path
sys.path.append(os.getcwd())

from app.db.session import SessionLocal, engine
from app.db.base import Base
from app import crud, schemas
from app.db import models
from app.core import security

# Create Tables
Base.metadata.create_all(bind=engine)

# Create Tables
Base.metadata.create_all(bind=engine)

# Redirect output to file
sys.stdout = open("backend_test_log.txt", "w", encoding="utf-8")
sys.stderr = sys.stdout

from sqlalchemy import inspect

def test_backend():
    print("DEBUG: Inspecting DB Tables...")
    inspector = inspect(engine)
    for table_name in inspector.get_table_names():
        print(f"Table: {table_name}")
        for column in inspector.get_columns(table_name):
            print(f"  - {column['name']} ({column['type']})")

    db = SessionLocal()
    try:
        print("1. Creating Test User...")
        user_in = schemas.UserCreate(
            email="test_crash_check@example.com",
            password="password123",
            first_name="Test",
            last_name="User"
        )
        # Check if exists
        user = db.query(models.User).filter(models.User.email == user_in.email).first()
        if not user:
            print("   User not found, creating new...")
            user = models.User(
                email=user_in.email,
                password_hash=security.get_password_hash(user_in.password),
                first_name=user_in.first_name,
                last_name=user_in.last_name,
                age=25
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        print(f"   User created: {user.user_id}")

        print("2. Simulating Journal Entry (Calling AI)...")
        journal_in = schemas.JournalCreate(
            journal_text="I am feeling nervous because I have exams tomorrow."
        )
        
        # This function is async in the API, but crud might be sync or async?
        # Let's check crud.py... it is async def create in the file view I saw earlier!
        # "async def create(self, db: Session, ...)"
        
        # So I need to run this in an event loop
        loop = asyncio.get_event_loop()
        journal = loop.run_until_complete(crud.journal.create(db=db, obj_in=journal_in, user_id=user.user_id))
        
        print("\nSUCCESS! Journal Created.")
        print(f"ID: {journal.entry_id}")
        print(f"Sentiment: {journal.sentiment_score}")
        print(f"Emotion: {journal.emotion_label}")
        print(f"Keywords: {journal.keywords}")
        print(f"Recommendations: {journal.ai_recommendation}")

    except Exception as e:
        print("\nFAILED with Exception:")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_backend()
