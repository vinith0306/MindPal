from typing import List, Optional
from sqlalchemy.orm import Session
from app import schemas
from app.db import models

class CRUDJournal:
    async def create(self, db: Session, obj_in: schemas.JournalCreate, user_id: int) -> models.Journal:
        # 1. Analyze text with AI (Gemini) - Run in Threadpool to avoid blocking Async Loop
        from app.services import ai_service
        from fastapi.concurrency import run_in_threadpool
        
        try:
            sentiment, emotion_label, keywords, recommendations = await run_in_threadpool(ai_service.analyze_journal_entry, obj_in.journal_text, db)
        except Exception as e:
            print(f"AI Service Error: {e}")
            sentiment, emotion_label, keywords, recommendations = 0.0, "Neutral", "System Error", "Error generating recommendations"

        # 2. Save RAW Text to MongoDB
        from app.db.session import mongo_db
        mongo_id = "mongo_error_backup"
        
        try:
            mongo_doc = {
                "user_id": user_id,
                "content": obj_in.journal_text,
                "sentiment": sentiment,
                "emotion": emotion_label,
                "timestamp": "ISODate()" 
            }
            result = await mongo_db.journals.insert_one(mongo_doc)
            mongo_id = str(result.inserted_id)
        except Exception as e:
             print(f"MongoDB Error (Ensure it is running): {e}")

        # 3. Save Analysis & Metadata to MySQL
        db_obj = models.Journal(
            journal_text=obj_in.journal_text[:200] + "...", # Store snippet only in SQL? Or full text if preferred
            mongo_id=mongo_id, # We need to add this column to SQL model first!
            user_id=user_id,
            sentiment_score=sentiment,
            emotion_label=emotion_label,
            keywords=keywords,
            ai_recommendation=recommendations
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        
        return db_obj

    def get_multi_by_owner(self, db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[models.Journal]:
        return db.query(models.Journal).filter(models.Journal.user_id == user_id).order_by(models.Journal.datetime.desc()).offset(skip).limit(limit).all()

    def get(self, db: Session, entry_id: int) -> Optional[models.Journal]:
        return db.query(models.Journal).filter(models.Journal.entry_id == entry_id).first()

journal = CRUDJournal()
