import os
import sys
import tempfile
import zipfile
import shutil
from datetime import datetime
from dotenv import load_dotenv

# Ensure backend directory is in the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load environment variables
load_dotenv(override=False)

# Also load from root directory env just in case
root_env = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '.env')
if os.path.exists(root_env):
    load_dotenv(root_env, override=False)

def export_sql_database(db_url, output_dir):
    print("\n--- [1/4] Exporting SQL Database (RDBMS) ---")
    print(f"Source Connection URI: {db_url}")
    try:
        from sqlalchemy import create_engine, inspect, text
        import json
        
        # If it is SQLite, we can just copy the file directly as well, but exporting as JSON is cleaner
        engine = create_engine(db_url)
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        os.makedirs(output_dir, exist_ok=True)
        
        with engine.connect() as conn:
            for table in tables:
                print(f"  - Reading table: '{table}'")
                result = conn.execute(text(f"SELECT * FROM `{table}`"))
                columns = result.keys()
                rows = []
                for row in result:
                    row_dict = {}
                    for col, val in zip(columns, row):
                        if hasattr(val, 'isoformat'):
                            row_dict[col] = val.isoformat()
                        elif hasattr(val, 'strftime'):
                            row_dict[col] = str(val)
                        else:
                            row_dict[col] = val
                    rows.append(row_dict)
                
                output_path = os.path.join(output_dir, f"sql_{table}.json")
                with open(output_path, "w", encoding="utf-8") as f:
                    json.dump(rows, f, indent=2, default=str)
                print(f"    Saved {len(rows)} records to {os.path.basename(output_path)}")
                
        # Also copy the raw sqlite db file if it's sqlite, for completeness
        if db_url.startswith("sqlite"):
            # extract path
            db_path = db_url.replace("sqlite:///", "")
            if os.path.exists(db_path):
                shutil.copy(db_path, os.path.join(output_dir, os.path.basename(db_path)))
                print(f"  - Copied raw SQLite database file: {os.path.basename(db_path)}")
                
        print("SQL database export successfully complete.")
        return True
    except Exception as e:
        print(f"Error exporting SQL database: {e}")
        return False

def export_mongo_database(output_dir):
    print("\n--- [2/4] Exporting MongoDB (NoSQL) ---")
    mongo_uri = os.getenv("MONGO_URI")
    mongo_server = os.getenv("MONGO_SERVER", "localhost")
    mongo_port = os.getenv("MONGO_PORT", "27018")
    mongo_db_name = os.getenv("MONGO_DB", "mental_health_nosql")
    
    if not mongo_uri:
        mongo_uri = f"mongodb://{mongo_server}:{mongo_port}"
        
    print(f"Source Database: {mongo_db_name} (via {mongo_server}:{mongo_port})")
    
    try:
        from pymongo import MongoClient
        from bson import json_util
        
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=2000)
        db = client[mongo_db_name]
        
        # Verify connection
        client.server_info()
        
        os.makedirs(output_dir, exist_ok=True)
        collections = db.list_collection_names()
        
        if not collections:
            print("  - No collections found to export.")
            
        for col_name in collections:
            print(f"  - Reading collection: '{col_name}'")
            cursor = db[col_name].find({})
            documents = list(cursor)
            
            output_path = os.path.join(output_dir, f"mongo_{col_name}.json")
            with open(output_path, "w", encoding="utf-8") as f:
                # Use bson json_util to serialize ObjectId and Datetime properly
                f.write(json_util.dumps(documents, indent=2))
            print(f"    Saved {len(documents)} documents to {os.path.basename(output_path)}")
            
        print("MongoDB export successfully complete.")
        return True
    except Exception as e:
        print(f"Error exporting MongoDB: {e}")
        print("  - Make sure MongoDB is running locally or check connection details.")
        return False

def compress_backup(source_dir, backup_zip_path):
    print("\n--- [3/4] Packaging & Compressing Archive ---")
    try:
        with zipfile.ZipFile(backup_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(source_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, source_dir)
                    zipf.write(file_path, arcname)
        size_mb = os.path.getsize(backup_zip_path) / (1024 * 1024)
        print(f"SUCCESS: Created backup archive: {os.path.basename(backup_zip_path)} ({size_mb:.3f} MB)")
        return True
    except Exception as e:
        print(f"Error compressing backup: {e}")
        return False

def upload_to_s3(file_path):
    print("\n--- [4/4] Uploading to AWS S3 Object Storage ---")
    aws_key = os.getenv("AWS_ACCESS_KEY_ID", "").strip()
    aws_secret = os.getenv("AWS_SECRET_ACCESS_KEY", "").strip()
    aws_region = os.getenv("AWS_DEFAULT_REGION", "eu-north-1").strip()
    s3_bucket = os.getenv("AWS_S3_BUCKET", "").strip()
    
    file_name = os.path.basename(file_path)
    
    if not aws_key or not aws_secret or not s3_bucket:
        print("[WARNING] AWS credentials or bucket name not found in .env.")
        # Local fallback
        local_backup_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "backups")
        os.makedirs(local_backup_dir, exist_ok=True)
        fallback_path = os.path.join(local_backup_dir, file_name)
        shutil.copy(file_path, fallback_path)
        print(f"FALLBACK: Backup saved locally instead at: \n  {fallback_path}")
        print("\nTo enable S3 upload, configure these in your .env file:")
        print("  AWS_ACCESS_KEY_ID=your_key")
        print("  AWS_SECRET_ACCESS_KEY=your_secret")
        print("  AWS_S3_BUCKET=your_bucket_name")
        print("  AWS_DEFAULT_REGION=your_region")
        return False
        
    try:
        import boto3
        from botocore.exceptions import NoCredentialsError
        
        print(f"Connecting to S3 Bucket: '{s3_bucket}' in region: '{aws_region}'...")
        s3 = boto3.client(
            's3',
            aws_access_key_id=aws_key,
            aws_secret_access_key=aws_secret,
            region_name=aws_region
        )
        
        print(f"Uploading '{file_name}' to S3...")
        s3.upload_file(file_path, s3_bucket, f"backups/{file_name}")
        
        print("\n==================================================")
        print(" SUCCESS: DATABASE BACKUP DEPLOYED TO AWS S3!")
        print("==================================================")
        print(f"Bucket: {s3_bucket}")
        print(f"File Key: backups/{file_name}")
        print("==================================================")
        return True
        
    except NoCredentialsError:
        print("AWS credentials error. Please verify AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")
        return False
    except Exception as e:
        print(f"S3 Upload failed: {e}")
        return False

def run_backup_job():
    print("==================================================")
    print("      MINDPAL DATABASE BACKUP & CLOUD S3 UPLOADER")
    print("==================================================")
    
    # Setup temporary directory for exports
    temp_dir = tempfile.mkdtemp()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    zip_name = f"mindpal_db_backup_{timestamp}.zip"
    temp_zip_path = os.path.join(tempfile.gettempdir(), zip_name)
    
    db_url = os.getenv("SQLALCHEMY_DATABASE_URI", "sqlite:///./mental_health_db.db")
    
    try:
        # 1. Export SQL database
        sql_success = export_sql_database(db_url, temp_dir)
        
        # 2. Export MongoDB database
        mongo_success = export_mongo_database(temp_dir)
        
        if not sql_success and not mongo_success:
            print("\n[ERROR] Both database exports failed. Aborting backup.")
            return False
            
        # 3. Compress files
        compress_success = compress_backup(temp_dir, temp_zip_path)
        
        # 4. Upload to S3
        if compress_success:
            return upload_to_s3(temp_zip_path)
        return False
            
    finally:
        # Cleanup temp directory and files
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        if os.path.exists(temp_zip_path):
            try:
                os.remove(temp_zip_path)
            except:
                pass

def main():
    run_backup_job()

if __name__ == "__main__":
    main()
