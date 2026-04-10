import os
from dotenv import load_dotenv


# Load environment variables

load_dotenv()


# Gemini API Configuration

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")


# App Configuration

APP_NAME = "AI Career Advisor Chatbot"
APP_VERSION = "1.0.0"


# Chat Memory / Token Control

MAX_CHAT_HISTORY = int(os.getenv("MAX_CHAT_HISTORY", 8))