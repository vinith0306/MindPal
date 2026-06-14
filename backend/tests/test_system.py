import requests
import pytest

# Base URL for the running server
BASE_URL = "http://127.0.0.1:8000"

# --- System Test 1: Root Reachability ---
def test_live_server_root():
    try:
        response = requests.get(f"{BASE_URL}/")
        assert response.status_code == 200
        assert "Backend is Running" in response.text
    except requests.exceptions.ConnectionError:
        pytest.fail("Server is not running. Please start start_app.bat")

# --- System Test 2: API Documentation (Swagger) ---
def test_live_swagger_docs():
    try:
        response = requests.get(f"{BASE_URL}/docs")
        assert response.status_code == 200
        assert "Swagger UI" in response.text or "swagger" in response.text.lower()
    except requests.exceptions.ConnectionError:
        pytest.fail("Server is not running.")

# --- System Test 3: OpenAPI JSON ---
def test_live_openapi_json():
    try:
        response = requests.get(f"{BASE_URL}/openapi.json")
        assert response.status_code == 200
        data = response.json()
        assert "openapi" in data
        assert "paths" in data
    except requests.exceptions.ConnectionError:
        pytest.fail("Server is not running.")

# --- System Test 4: ReDoc Documentation ---
def test_live_redoc():
    try:
        response = requests.get(f"{BASE_URL}/redoc")
        assert response.status_code == 200
        assert "ReDoc" in response.text
    except requests.exceptions.ConnectionError:
        pytest.fail("Server is not running.")

# --- System Test 5: Non-Existent Route Handling ---
def test_live_Server_404():
    try:
        response = requests.get(f"{BASE_URL}/this-page-does-not-exist")
        assert response.status_code == 404
        assert "detail" in response.json()
    except requests.exceptions.ConnectionError:
        pytest.fail("Server is not running.")
