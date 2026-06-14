from typing import Any, List, Dict
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app import schemas, crud
from app.api import deps
from app.db import models

router = APIRouter()

@router.get("/stats")
def get_dashboard_stats(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Get aggregated dashboard statistics.
    """
    # 1. Recent Journals (Limit to 5 for UI)
    recent_journals = crud.journal.get_multi_by_owner(db=db, user_id=current_user.user_id, limit=5)

    # Calculate Actual Total Count
    total_count = db.query(models.Journal).filter(models.Journal.user_id == current_user.user_id).count()
    
    # 2. Mood Counts
    mood_counts = db.query(models.Journal.emotion_label, func.count(models.Journal.entry_id))\
        .filter(models.Journal.user_id == current_user.user_id)\
        .group_by(models.Journal.emotion_label).all()
        
    mood_distribution = {label: count for label, count in mood_counts if label}
    
    # 3. Average Sentiment
    avg_sentiment = db.query(func.avg(models.Journal.sentiment_score))\
        .filter(models.Journal.user_id == current_user.user_id).scalar() or 0.0
        
    return {
        "total_entries": total_count, 
        "average_sentiment": round(avg_sentiment, 2),
        "mood_distribution": mood_distribution,
        "recent_activity": [schemas.Journal.model_validate(j) for j in recent_journals]
    }
