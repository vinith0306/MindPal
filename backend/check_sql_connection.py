from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
import sys

from app.core.config import settings
import sys
import os

# Add current directory to path to find "app"
sys.path.append(os.getcwd())

SQLALCHEMY_DATABASE_URI = settings.SQLALCHEMY_DATABASE_URI

def check_sql():
    print(f"Connecting to {SQLALCHEMY_DATABASE_URI}...")
    try:
        engine = create_engine(SQLALCHEMY_DATABASE_URI)
        connection = engine.connect()
        print("SUCCESS: MySQL connection established!")
        connection.close()
    except OperationalError as e:
        print(f"FAILURE: Could not connect to MySQL.")
        print(f"Error: {e}")
        if "Access denied" in str(e):
             print("Check your username and password.")
        elif "Can't connect to MySQL server" in str(e):
             print("Check if MySQL server is running on localhost:3306.")
        elif "Unknown database" in str(e):
             print("Database 'mental_health_db' does not exist.")
        sys.exit(1)
    except Exception as e:
        print(f"FAILURE: An unexpected error occurred.")
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    check_sql()
