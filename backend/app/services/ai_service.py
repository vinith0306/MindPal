import logging
import re
import os
from app.db import models
from sqlalchemy.orm import Session

logger = logging.getLogger(__name__)

# --- GLOBAL VARIABLES ---
emotion_classifier = None
vader_analyzer = None

# --- ANALYSIS LOGIC ---

def analyze_journal_entry(text: str, db: Session):
    """
    Advanced Analysis using Gemini.
    Extracts: Emotion, Sentiment, Keywords, Tips.
    """
    if not chat_model:
        logger.error("Gemini model not loaded.")
        return 0.0, "Neutral", "System Error", ""

    prompt = f"""
    You are a senior clinical NLP engineer and affective computing expert.
    Your task is to analyze the following journal entry to detect emotions, sentiment, and provide recommendations.
    
    ENTRY: "{text}"

    🟢 CORE OBJECTIVE
    Detect accurate, varied human emotions (beyond just happy/sad).
    Assign a realistic sentiment score (-1.0 to +1.0).
    Generate emotion-specific recommendations.
    
    🟢 STEP 1: EMOTION DETECTION
    Choose the most specific emotion from these categories:
    - POSITIVE: joy, gratitude, hope, relief, confidence, pride, love, calm, excitement, optimism.
    - NEUTRAL/MIXED: neutral, curiosity, confusion, uncertainty, reflection, boredom, indifference.
    - NEGATIVE (LOW): sadness, disappointment, loneliness, self-doubt, regret, guilt, frustration.
    - NEGATIVE (HIGH): anxiety, fear, stress, overwhelm, anger, panic, hopelessness, grief.
    - CRISIS: others (worthlessness, self-harm, suicidal).

    🟢 STEP 2: SENTIMENT SCORE
    -1.0 (Extreme Negative) to +1.0 (Extreme Positive).
    - Positive Emotions -> +0.3 to +0.9
    - Neutral/Mixed -> -0.2 to +0.2
    - Negative (Low) -> -0.3 to -0.6
    - Negative (High) -> -0.6 to -1.0

    🟢 STEP 3: OUTPUT FORMAT
    Return a STRICT JSON object with these exact keys:
    {{
      "emotion": "The primary detected emotion (String)",
      "emotion_intensity": "low, medium, or high (String)",
      "sentiment_score": Float (-1.0 to 1.0),
      "sentiment_label": "Positive, Neutral, or Negative (String)",
      "emotion_explanation": "A specific 1-2 sentence clinical explanation of why this emotion was detected based on the text.",
      "keywords": "Comma-separated string of top 3 key topics/themes (String)",
      "recommendations": ["Tip 1", "Tip 2", "Tip 3"] (List of 3 ELABORATED, specific mental health interventions. Do not just say 'Breathe', explain HOW: 'Practice Box Breathing: Inhale 4s, Hold 4s, Exhale 4s'),
      "crisis_detected": Boolean (true if self-harm/suicide risk detected)
    }}
    
    Ensure the JSON is valid and contains NO additional text or markdown formatting.
    """

    try:
        print(f"DEBUG AI: Generating content for text: {text[:50]}...")
        response = chat_model.generate_content(prompt)
        print(f"DEBUG AI: Raw Response: {response.text}")
        
        import json
        
        # Clean response if it contains markdown code blocks
        clean_text = response.text.replace("```json", "").replace("```", "").strip()
        data = json.loads(clean_text)
        
        sentiment = float(data.get("sentiment_score", 0.0))
        emotion = data.get("emotion", "Neutral")
        explanation = data.get("emotion_explanation", "")
        
        # Use keywords if provided, else generic
        keywords = data.get("keywords", "General")
        if isinstance(keywords, list):
            keywords = ", ".join(keywords)
            
        raw_recs = data.get("recommendations", [])
        
        # Prepend explanation to recommendations so it successfully saves to DB (as we lack a dedicated column)
        # This ensures the user sees the explanation in the UI list.
        final_recs = []
        if explanation:
            final_recs.append(f"🧠 Analysis: {explanation}")
        final_recs.extend(raw_recs)
        
        # Convert list to string for DB storage
        rec_str = " | ".join(final_recs)
        
        # Log crisis if detected (Mock handling for now)
        if data.get("crisis_detected"):
            logger.warning(f"CRISIS DETECTED for entry: {text[:20]}...")
            emotion = "CRISIS - " + emotion
        
        return sentiment, emotion, keywords, rec_str
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        logger.error(f"AI Analysis Failed: {e}")
        # Fallback
        return 0.0, "Neutral", "System Error", "Try deep breathing."

def get_recommendations(emotion_label: str) -> list[str]:
    """
    Returns tailored recommendations based on emotion.
    """
    recommendations = {
        "joy": [
            "Write down 3 things you are grateful for.",
            "Share your happiness with a friend.",
            "Take a photo of something that makes you smile.",
            "Treat yourself to a small reward."
        ],
        "sadness": [
            "Try a 5-minute deep breathing exercise.",
            "Listen to comforting music.",
            "Write a letter to yourself showing compassion.",
            "Take a short walk outside."
        ],
        "anger": [
            "Practice the 4-7-8 breathing technique.",
            "Write down what is making you angry, then tear up the paper.",
            "Do a quick physical workout to release energy.",
            "Step away from the situation for 10 minutes."
        ],
        "fear": [
            "Focus on grounding yourself: Identify 5 things you can see.",
            "Write down your worries and challenge them.",
            "Listen to a guided meditation for anxiety.",
            "Hold an ice cube to shock your senses back to the present."
        ],
        "surprise": [
            "Take a moment to process the news.",
            "Write down how this changes your plans.",
            "Talk to someone you trust about it."
        ],
        "love": [
            "Express your appreciation to someone.",
            "Write a love letter (even if you don't send it).",
            "Do a random act of kindness."
        ],
        "neutral": [
            "Set a small goal for the day.",
            "Read a few pages of a book.",
            "De-clutter a small area of your space.",
            "Drink a glass of water."
        ]
    }
    return recommendations.get(emotion_label.lower(), recommendations["neutral"])

# --- GEMINI SETUP ---
import google.generativeai as genai
from app.core.config import settings

# Configure Gemini
try:
    genai.configure(api_key=settings.GEMINI_API_KEY)
    chat_model = genai.GenerativeModel('gemini-2.5-flash')
    logger.info("✅ Gemini AI Configured Successfully")
except Exception as e:
    logger.error(f"❌ Gemini Configuration Failed: {e}")
    chat_model = None

SYSTEM_PROMPT = """
You are 'MindPal', a compassionate and empathetic AI mental health companion. 
Your goal is to provide a safe, non-judgmental space for users to express their feelings.
- validate the user's emotions (e.g., "It sounds like you're going through a tough time").
- Ask open-ended questions to encourage reflection.
- Offer gentle, evidence-based coping strategies (branding them as 'tips' or 'ideas').
- NEVER give medical advice or diagnosis. If someone mentions self-harm or suicide, strictly provide emergency resources and encourage seeking professional help.
- Keep responses concise (under 3 sentences) unless the user asks for detailed advice.
- Be warm, human-like, and supportive.
"""

def generate_chat_response(message: str, history: list) -> str:
    """
    Generates a response using Google's Gemini AI.
    Maintains context using the provided history.
    """
    if not chat_model:
        return "I'm having trouble connecting to my brain right now. Please check my API key configuration."

    try:
        # Convert history to Gemini format if needed (list of dicts)
        # Assuming history is list of db objects: [{sender: 'user', message_text: '...'}, ...]
        
        chat_session = chat_model.start_chat(history=[])
        
        # We manually inject the system context into the first message or history
        # For 'gemini-pro', we can just use the chat session
        
        # 1. Provide Context (System Prompt + History)
        python_history = []
        python_history.append({"role": "user", "parts": [SYSTEM_PROMPT]})
        python_history.append({"role": "model", "parts": ["Understood. I am MindPal, ready to listen and support."]})
        
        for msg in history:
            # chat.py converts to {'role': 'user'/'assistant', 'content': '...'}
            role = "user" if msg['role'] == 'user' else "model"
            python_history.append({"role": role, "parts": [msg['content']]})
            
        # 2. Start a chat session with this history
        chat = chat_model.start_chat(history=python_history)
        
        # 3. Send the new message
        response = chat.send_message(message)
        return response.text
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        logger.error(f"Gemini API Error: {e}")
        return f"I'm sorry, I'm having a little trouble thinking clearly right now. (Error: {str(e)})"
