from sqlalchemy import create_engine, text

def check_old():
    url = "mysql+pymysql://root:123456@localhost:3306/mental_health_db"
    try:
        engine = create_engine(url)
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version();"))
            print(f"SUCCESS: Connected with 123456. Version: {result.fetchone()[0]}")
            return True
    except Exception as e:
        print(f"FAILURE: 123456 failed. Error: {e}")
        return False

if __name__ == "__main__":
    check_old()
