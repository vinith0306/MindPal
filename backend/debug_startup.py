print("DEBUG: Starting detailed import trace...")

print("DEBUG: Importing sys and os...")
import sys
import os
print("DEBUG: Done.")

print("DEBUG: Importing FastAPI...")
from fastapi import FastAPI
print("DEBUG: Done.")

print("DEBUG: Importing SQLAlchemy engine...")
# We do this manually to catch the hang
try:
    from app.core.config import settings
    print(f"DEBUG: Config loaded. DB URI: {settings.SQLALCHEMY_DATABASE_URI}")
    
    from sqlalchemy import create_engine
    print("DEBUG: Creating Engine...")
    engine = create_engine(settings.SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread": False})
    print("DEBUG: Engine created.")
    
    print("DEBUG: Testing DB Connection...")
    with engine.connect() as conn:
        print("DEBUG: DB Connection successful!")
except Exception as e:
    print(f"DEBUG: DB ERROR: {e}")

print("DEBUG: Importing internal API routers (this triggers other imports)...")

print("DEBUG: Importing auth...")
from app.api import auth
print("DEBUG: Done.")

print("DEBUG: Importing journals...")
from app.api import journals
print("DEBUG: Done.")

print("DEBUG: Importing dashboard...")
from app.api import dashboard
print("DEBUG: Done.")

print("DEBUG: Importing chat (this likely imports AI service)...")
from app.api import chat
print("DEBUG: Done.")

print("DEBUG: Importing main application...")
from app.main import app
print("DEBUG: App loaded successfully!")
