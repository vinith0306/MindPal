
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import sys
import os
from dotenv import load_dotenv

# Load .env explicitly to be sure
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB = os.getenv("MONGO_DB", "mental_health_nosql")

async def check_mongo():
    if not MONGO_URI:
        print("FAILURE: MONGO_URI not found in .env")
        sys.exit(1)

    print(f"Connecting to Cloud MongoDB...")
    # Mask password for display
    print(f"URI: {MONGO_URI.split('@')[1] if '@' in MONGO_URI else 'Invalid URI'}")

    try:
        client = AsyncIOMotorClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        
        # The ismaster command is cheap and does not require auth.
        await client.admin.command('ismaster')
        print("SUCCESS: Cloud MongoDB connection established!")
        
        # Check database access
        db = client[MONGO_DB]
        collections = await db.list_collection_names()
        print(f"Collections in '{MONGO_DB}': {collections}")
        
    except Exception as e:
        print(f"FAILURE: Could not connect to Cloud MongoDB.")
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(check_mongo())
