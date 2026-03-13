import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys from environment variables (safer than hardcoding)
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

if not all([GEMINI_API_KEY, ELEVENLABS_API_KEY, PEXELS_API_KEY]):
    raise ValueError("Missing required API keys in .env file. Copy .env.example to .env and fill in your keys.")

# Channel Configuration
CHANNEL_NICHE = os.getenv("CHANNEL_NICHE", "Make Money Online with AI")
TARGET_AUDIENCE = os.getenv("TARGET_AUDIENCE", "Entrepreneurs aged 18-35")
VIDEOS_PER_DAY = int(os.getenv("VIDEOS_PER_DAY", "3"))
UPLOAD_TIMES = os.getenv("UPLOAD_TIMES", "09:00,14:00,19:00").split(",")
VOICE_ID = os.getenv("VOICE_ID", "21m00Tcm4TlvDq8ikWAM")  # ElevenLabs Rachel voice