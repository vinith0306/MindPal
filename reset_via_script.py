from sqlalchemy import create_engine, text
import time

def reset():
    print("Connecting with empty password...")
    # Connecting to mysql DB directly
    url = "mysql+pymysql://root:@localhost:3306/mysql"
    try:
        engine = create_engine(url)
        with engine.connect() as conn:
            print("Connected. Flushing privileges...")
            conn.execute(text("FLUSH PRIVILEGES;"))
            
            print("Creating admin user...")
            conn.execute(text("CREATE USER IF NOT EXISTS 'admin'@'localhost' IDENTIFIED BY 'password';"))
            conn.execute(text("GRANT ALL PRIVILEGES ON *.* TO 'admin'@'localhost' WITH GRANT OPTION;"))
            
            print("Resetting root password...")
            # Note: For mysql_native_password compatibility if needed, but default caching_sha2 is fine for pymysql usually
            conn.execute(text("ALTER USER 'root'@'localhost' IDENTIFIED BY 'password';"))
            
            conn.execute(text("FLUSH PRIVILEGES;"))
            print("SUCCESS: Reset done.")
            conn.commit()
    except Exception as e:
        print(f"FAILURE during reset: {e}")

if __name__ == "__main__":
    reset()
