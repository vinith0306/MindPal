import google.generativeai as genai
from app.core.config import settings
import os

print(f"Checking models for API Key: {settings.GEMINI_API_KEY[:5]}...")

try:
    genai.configure(api_key=settings.GEMINI_API_KEY)
    print("Listing available models...")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
except Exception as e:
    print(f"Error: {e}")
