
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import sys

# Hardcoded from config to be sure, or we could import
MONGO_SERVER = "localhost"
MONGO_PORT = 27018
MONGO_DB = "mental_health_nosql"

async def check_mongo():
    uri = f"mongodb://{MONGO_SERVER}:{MONGO_PORT}"
    print(f"Connecting to {uri}...")
    client = AsyncIOMotorClient(uri, serverSelectionTimeoutMS=5000)
    try:
        # The ismaster command is cheap and does not require auth.
        await client.admin.command('ismaster')
        print("SUCCESS: MongoDB connection established!")
        
        # Check database access
        db = client[MONGO_DB]
        collections = await db.list_collection_names()
        print(f"Collections in '{MONGO_DB}': {collections}")
        
    except Exception as e:
        print(f"FAILURE: Could not connect to MongoDB.")
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(check_mongo())
