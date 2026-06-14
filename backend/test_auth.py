import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"

def test_auth():
    email = "test_user_123@example.com"
    password = "password123"
    
    print(f"Testing Auth for {email}...")

    # 1. Register
    print("\n[1] Registering...")
    reg_data = {
        "email": email,
        "password": password,
        "first_name": "Test",
        "last_name": "User"
    }
    r = requests.post(f"{BASE_URL}/auth/register", json=reg_data)
    if r.status_code == 200:
        print("✅ Registration Success")
    elif r.status_code == 400 and "exists" in r.text:
        print("✅ User already exists (OK)")
    else:
        print(f"❌ Registration Failed: {r.status_code} - {r.text}")
        return

    # 2. Login
    print("\n[2] Logging in...")
    login_data = {
        "username": email,
        "password": password
    }
    r = requests.post(f"{BASE_URL}/auth/login", data=login_data)
    
    if r.status_code != 200:
        print(f"❌ Login Failed: {r.status_code} - {r.text}")
        return
        
    token = r.json()["access_token"]
    print("✅ Login Success! Token obtained.")

    # 3. Get Me
    print("\n[3] Getting User Profile...")
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{BASE_URL}/users/me", headers=headers)
    
    if r.status_code == 200:
        print(f"✅ Profile Verified: {r.json()['email']}")
    else:
        print(f"❌ Get Profile Failed: {r.status_code} - {r.text}")

if __name__ == "__main__":
    try:
        test_auth()
    except Exception as e:
        print(f"❌ Script Error: {e}")
