import pymysql
import os
from dotenv import load_dotenv

load_dotenv(override=True)

# Parse the URI manually or just use the known credentials since we just set them
# URI format: mysql+pymysql://admin:password@localhost:3306/mental_health_db
DB_NAME = "mental_health_db"

try:
    print(f"Connecting to MySQL server to check for '{DB_NAME}'...")
    # Connect to server, not specific DB yet
    conn = pymysql.connect(host='localhost', user='admin', password='password', port=3306)
    
    with conn.cursor() as cursor:
        cursor.execute(f"SHOW DATABASES LIKE '{DB_NAME}'")
        result = cursor.fetchone()
        
        if result:
            print(f"SUCCESS: Database '{DB_NAME}' already exists.")
        else:
            print(f"Database '{DB_NAME}' not found. Creating it...")
            cursor.execute(f"CREATE DATABASE {DB_NAME}")
            print(f"SUCCESS: Database '{DB_NAME}' created.")
            
    conn.close()
except Exception as e:
    print(f"FAILURE: {e}")
