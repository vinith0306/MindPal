from datetime import timedelta, date
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app import schemas
from app.api import deps
from app.core import security
from app.core.config import settings
from app.db import models

router = APIRouter()

@router.post("/register", response_model=schemas.User)
def register_user(
    user_in: schemas.UserCreate,
    db: Session = Depends(deps.get_db)
) -> Any:
    """
    Create new user.
    """
    print(f"DEBUG REGISTER: Start. Email: {user_in.email}")
    
    print("DEBUG REGISTER: Checking if user exists...")
    user = db.query(models.User).filter(models.User.email == user_in.email).first()
    print(f"DEBUG REGISTER: User fetch result: {user}")
    
    if user:
        print("DEBUG REGISTER: User already exists.")
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system.",
        )
    
    # Calculate age if dob is provided
    age = None
    dob_date = None
    if user_in.dob:
        try:
            # Handle string input for dob if needed (YYYY-MM-DD)
            if isinstance(user_in.dob, str):
                dob_date = date.fromisoformat(user_in.dob)
            else:
                dob_date = user_in.dob
                
            today = date.today()
            age = today.year - dob_date.year - ((today.month, today.day) < (dob_date.month, dob_date.day))
        except ValueError:
            print(f"Error parsing date: {user_in.dob}")
            pass

    print("DEBUG REGISTER: Creating user object...")
    user = models.User(
        email=user_in.email,
        password_hash=security.get_password_hash(user_in.password),
        first_name=user_in.first_name,
        last_name=user_in.last_name,
        dob=dob_date,
        age=age
    )
    
    print("DEBUG REGISTER: Adding to DB session...")
    db.add(user)
    
    print("DEBUG REGISTER: Committing...")
    try:
        db.commit()
        print("DEBUG REGISTER: Commit successful.")
    except Exception as e:
        print(f"DEBUG REGISTER: Commit FAILED! Error: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    print("DEBUG REGISTER: Refreshing user...")
    db.refresh(user)
    print("DEBUG REGISTER: Done.")
    return user

@router.post("/login", response_model=schemas.Token)
def login_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(deps.get_db)
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not security.verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=400, detail="Incorrect email or password"
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            subject=user.user_id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.post("/google", response_model=schemas.Token)
def google_login(
    payload: schemas.GoogleVerifyRequest,
    db: Session = Depends(deps.get_db)
) -> Any:
    """
    Verify Google Token and login/register user.
    """
    print(f"DEBUG: /auth/google called with token length: {len(payload.token)}")
    try:
        print("DEBUG: Importing google.oauth2.id_token...")
        from google.oauth2 import id_token
        from google.auth.transport import requests
        print("DEBUG: Import successful.")
        
        # Verify the token
        print(f"DEBUG: Verifying token with Client ID: {settings.GOOGLE_CLIENT_ID[:10]}...")
        id_info = id_token.verify_oauth2_token(
            payload.token, 
            requests.Request(), 
            audience=settings.GOOGLE_CLIENT_ID,
            clock_skew_in_seconds=10
        )
        print("DEBUG: Token verified successfully.")

        email = id_info.get('email')
        print(f"DEBUG: Email from token: {email}")
        
        first_name = id_info.get('given_name', 'Google')
        last_name = id_info.get('family_name', 'User')

        if not email:
            raise HTTPException(status_code=400, detail="Google token does not contain email")

        # Check if user exists
        user = db.query(models.User).filter(models.User.email == email).first()
        
        if not user:
            print(f"DEBUG: User {email} not found, creating new user...")
            # Auto-register
            user = models.User(
                email=email,
                password_hash=security.get_password_hash("google_oauth_user"), # Dummy password
                first_name=first_name,
                last_name=last_name,
                dob=None, 
                age=None
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            print("DEBUG: User created.")
        else:
            print("DEBUG: User found.")

        # Generate JWT
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        return {
            "access_token": security.create_access_token(
                subject=user.user_id, expires_delta=access_token_expires
            ),
            "token_type": "bearer",
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Google Login Error: {e}")
        # Return exact error for debugging
        raise HTTPException(status_code=400, detail=f"Google Login Failed: {str(e)}")
