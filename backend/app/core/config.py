import os
import tempfile
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Mental Health System"
    API_V1_STR: str = "/api/v1"
    
    # DATABASE SETTINGS
    # SQLALCHEMY_DATABASE_URI: str = f"sqlite:///{os.path.join(tempfile.gettempdir(), 'mindpal_sql_app_v2.db')}"
    
    # MYSQL CONNECTION STRING
    # Format: mysql+pymysql://<username>:<password>@<host>:<port>/<database_name>
    # Make sure you have created a database named 'mental_health_db' in MySQL Workbench!
    SQLALCHEMY_DATABASE_URI: str = "mysql+pymysql://root:password@localhost:3306/mental_health_db"
    
    # MONGODB SETTINGS
    MONGO_URI: Optional[str] = None
    MONGO_SERVER: str = "localhost"
    MONGO_PORT: int = 27018
    MONGO_DB: str = "mental_health_nosql"
    
    # SECURITY
    SECRET_KEY: str = "SUPER_SECRET_KEY_CHANGE_IN_PRODUCTION"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Google OAuth
    # Google OAuth
    GOOGLE_CLIENT_ID: str = "72807350340-jel2ks9snhtg11c1msbotmes0ag5d5k3.apps.googleusercontent.com" 

    # AI API Keys
    GEMINI_API_KEY: str = "AIzaSyAmmRqV0yC7RS5ech05ZVKnLJ_fF5yv7eM"

    # AWS SETTINGS (loaded from environment)
    AWS_ACCESS_KEY_ID: Optional[str] = None
    AWS_SECRET_ACCESS_KEY: Optional[str] = None
    AWS_DEFAULT_REGION: Optional[str] = "eu-north-1"
    
    # CLOUDWATCH LOGGING
    CLOUDWATCH_LOG_GROUP: str = "mindpal-app-logs"
    CLOUDWATCH_LOG_STREAM: str = "backend-service"


    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
