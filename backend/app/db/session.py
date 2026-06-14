from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

# Database Engine Setup
if settings.SQLALCHEMY_DATABASE_URI.startswith("sqlite"):
    engine = create_engine(
        settings.SQLALCHEMY_DATABASE_URI,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(
        settings.SQLALCHEMY_DATABASE_URI,
        pool_pre_ping=True
    )
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# MongoDB Setup
if settings.MONGO_URI:
    mongo_client = AsyncIOMotorClient(settings.MONGO_URI)
else:
    mongo_client = AsyncIOMotorClient(f"mongodb://{settings.MONGO_SERVER}:{settings.MONGO_PORT}")
mongo_db = mongo_client[settings.MONGO_DB]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
