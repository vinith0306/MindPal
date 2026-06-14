from typing import Any
from fastapi import APIRouter, Depends
from app import schemas
from app.api import deps
from app.db import models

router = APIRouter()

@router.get("/me", response_model=schemas.User)
def read_user_me(
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Get current user.
    """
    print(f"DEBUG: /users/me returning user: {current_user.email} (ID: {current_user.user_id})")
    return current_user
