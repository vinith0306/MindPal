import pytest
from app.core.security import get_password_hash, verify_password
from app.services.ai_service import get_recommendations

# --- Unit Test 1: Password Hashing ---
def test_password_hashing():
    password = "secret_password"
    hashed = get_password_hash(password)
    
    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("wrong_password", hashed) is False

# --- Unit Test 2: Recommendation Logic ---
def test_get_recommendations():
    # Test existing key
    recs = get_recommendations("Sadness")
    assert isinstance(recs, list)
    assert len(recs) > 0
    
    # Test fallback
    recs_fallback = get_recommendations("NonExistentEmotion")
    assert isinstance(recs_fallback, list)
    assert len(recs_fallback) > 0  # Should return neutral recommendations

# --- Unit Test 3: User Model Logic ---
def test_user_model_hashing():
    # Verify that we can manually verify a hash separate from the auth flow
    pwd = "my_secure_password"
    hashed = get_password_hash(pwd)
    assert verify_password(pwd, hashed) is True

# --- Unit Test 4: Settings Load ---
def test_settings_load():
    from app.core.config import settings
    assert settings.PROJECT_NAME is not None
    assert settings.API_V1_STR == "/api/v1"

# --- Unit Test 5: Empty Recommendation ---
def test_empty_mood_recommendation():
    # Test with empty string
    recs = get_recommendations("")
    assert len(recs) > 0 # Should fallback to default
