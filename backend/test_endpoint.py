import requests
import json

URL = "http://127.0.0.1:8002/api/v1/journals/"

print(f"Testing POST to {URL}...")
try:
    # We expect 401 Unauthorized because we have no token, but that proves the endpoint exists and is reachable.
    response = requests.post(URL, json={"journal_text": "test"}, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"FAILED to connect: {e}")
