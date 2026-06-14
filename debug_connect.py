import pymysql
try:
    print("Connecting...")
    conn = pymysql.connect(host='127.0.0.1', user='admin', password='password', port=3306)
    print("SUCCESS: Connected to MySQL via pymysql")
    conn.close()
except Exception as e:
    print(f"FAIL: {e}")
