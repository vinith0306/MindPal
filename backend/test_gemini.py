import google.generativeai as genai
import os
import sys

# URL for proxy check (optional)
# os.environ['HTTP_PROXY'] = '...' 

# Hardcoded key logic to test direct access
# Please replace this with the key you just gave if it fails to import from config
try:
    from app.core.config import settings
    API_KEY = settings.GEMINI_API_KEY
    print(f"DEBUG: Loaded API Key from config: {API_KEY[:5]}...{API_KEY[-5:]}")
except Exception as e:
    print(f"DEBUG: Could not load config: {e}")
    API_KEY = input("Enter API Key manually: ")

try:
    print("DEBUG: Configuring Gemini...")
    genai.configure(api_key=API_KEY)
    
    print("DEBUG: Listing available models...")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f" - {m.name}")

    print("DEBUG: initializing Model (gemini-2.5-flash)...")
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    print("DEBUG: Sending test message 'Hello'...")
    response = model.generate_content("Hello, are you working?")
    
    print(f"DEBUG: Response received: {response.text}")
    print("✅ SUCCESS! Gemini is working.")

except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
