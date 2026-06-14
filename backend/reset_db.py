import os
import tempfile

temp_dir = tempfile.gettempdir()
db_path = os.path.join(temp_dir, 'mindpal_sql_app.db')

print(f"Target DB Path: {db_path}")

if os.path.exists(db_path):
    try:
        os.remove(db_path)
        print("✅ SUCCESS: Database file deleted.")
    except Exception as e:
        print(f"❌ FAILED to delete database: {e}")
else:
    print("⚠️ Database file not found (already deleted?).")
