import urllib.request
try:
    print("Pinging http://127.0.0.1:8002/ ...")
    with urllib.request.urlopen("http://127.0.0.1:8002/") as response:
        print(f"Status: {response.getcode()}")
        print(f"Response: {response.read().decode()}")
except Exception as e:
    print(f"Failed to connect: {e}")
