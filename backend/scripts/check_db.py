import os
import sys
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from pymongo import MongoClient

# Add parent directory to path so we can import if needed, but here we just use libs
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

load_dotenv(override=True)

def check_mysql():
    print("-" * 30)
    print("Checking MySQL Connection...")
    print(f"DEBUG ENV BEFORE: {os.environ.get('SQLALCHEMY_DATABASE_URI')}")
    if 'SQLALCHEMY_DATABASE_URI' in os.environ:
        del os.environ['SQLALCHEMY_DATABASE_URI']
    load_dotenv(override=True)
    mysql_url = os.getenv("SQLALCHEMY_DATABASE_URI")
    print(f"URL: {mysql_url}")
    print(f"DEBUG ENV FILE CONTENT snippet: {open('.env').read()[:50] if os.path.exists('.env') else 'No .env found'}")
    
    if not mysql_url:
        print("ERROR: SQLALCHEMY_DATABASE_URI not found in .env")
        return False

    try:
        engine = create_engine(mysql_url)
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version();"))
            version = result.fetchone()[0]
            print(f"SUCCESS: Connected to MySQL. Version: {version}")
            return True
    except Exception as e:
        print(f"FAILURE: Could not connect to MySQL.\nError: {e}")
        return False

def check_mongo():
    print("-" * 30)
    print("Checking MongoDB Connection...")
    mongo_server = os.getenv("MONGO_SERVER", "localhost")
    mongo_port = os.getenv("MONGO_PORT", "27017")
    mongo_url = f"mongodb://{mongo_server}:{mongo_port}"
    print(f"URL: {mongo_url}")

    try:
        client = MongoClient(mongo_url, serverSelectionTimeoutMS=2000)
        # Force a connection check
        info = client.server_info()
        print(f"SUCCESS: Connected to MongoDB. Version: {info.get('version')}")
        return True
    except Exception as e:
        print(f"FAILURE: Could not connect to MongoDB.\nError: {e}")
        return False

if __name__ == "__main__":
    mysql_ok = check_mysql()
    mongo_ok = check_mongo()
    
    if mysql_ok and mongo_ok:
        print("\nAll systems operational.")
        sys.exit(0)
    else:
        print("\nSome connections failed.")
        sys.exit(1)
