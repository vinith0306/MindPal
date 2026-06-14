from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.db import models
from scripts.backup_to_s3 import run_backup_job

router = APIRouter()

@router.post("/", response_model=schemas.JournalWithAnalysis)
async def create_journal(
    journal_in: schemas.JournalCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Create new journal entry.
    """
    print(f"DEBUG API: Received journal entry from {current_user.email}")
    journal = await crud.journal.create(db=db, obj_in=journal_in, user_id=current_user.user_id)
    
    # Trigger automatic cloud backup in the background
    background_tasks.add_task(run_backup_job)
    
    return journal

@router.get("/", response_model=List[schemas.Journal])
def read_journals(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Retrieve journals.
    """
    return crud.journal.get_multi_by_owner(db=db, user_id=current_user.user_id, skip=skip, limit=limit)
