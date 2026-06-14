from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import datetime

from app import crud, schemas
from app.api import deps
from app.db import models
from app.services import ai_service
from scripts.backup_to_s3 import run_backup_job

router = APIRouter()

@router.get("/history", response_model=List[schemas.ChatMessage])
def get_chat_history(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
    skip: int = 0,
    limit: int = 50,
) -> Any:
    """
    Get chat history for the current user.
    """
    # Simply get all messages for the user's latest active session or all sessions
    # For simplicity, let's just get the latest session's messages
    session = db.query(models.ChatSession).filter(
        models.ChatSession.user_id == current_user.user_id
    ).order_by(models.ChatSession.start_time.desc()).first()

    if not session:
        return []

    return db.query(models.ChatMessage).filter(
        models.ChatMessage.session_id == session.session_id
    ).order_by(models.ChatMessage.timestamp.asc()).offset(skip).limit(limit).all()

@router.post("/message", response_model=schemas.ChatMessage)
async def send_chat_message(
    message_in: schemas.ChatMessageCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Send a message to the AI therapist and get a response.
    """
    # 1. Get or Create Session
    session = db.query(models.ChatSession).filter(
        models.ChatSession.user_id == current_user.user_id
    ).order_by(models.ChatSession.start_time.desc()).first()

    if not session:
        session = models.ChatSession(user_id=current_user.user_id)
        db.add(session)
        db.commit()
        db.refresh(session)
    
    # 2. Save User Message
    user_msg = models.ChatMessage(
        session_id=session.session_id,
        sender="user",
        message_text=message_in.message_text
    )
    db.add(user_msg)
    db.commit()

    # 3. Generate AI Response
    # Fetch recent context (last 10 messages)
    history_objs = db.query(models.ChatMessage).filter(
        models.ChatMessage.session_id == session.session_id
    ).order_by(models.ChatMessage.timestamp.desc()).limit(10).all()
    
    # Reverse to chronological order and format
    history = [
        {"role": "user" if msg.sender == "user" else "assistant", "content": msg.message_text}
        for msg in reversed(history_objs)
    ]

    from fastapi.concurrency import run_in_threadpool
    response_text = await run_in_threadpool(ai_service.generate_chat_response, message_in.message_text, history)

    # 4. Save AI Message
    ai_msg = models.ChatMessage(
        session_id=session.session_id,
        sender="ai",
        message_text=response_text
    )
    db.add(ai_msg)
    db.commit()
    db.refresh(ai_msg)

    # Trigger automatic cloud backup in the background
    background_tasks.add_task(run_backup_job)

    return ai_msg
