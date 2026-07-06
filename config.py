# Gemini API key & configuration

import os

from dotenv import load_dotenv

load_dotenv()


# ==========================================================
# Gemini
# ==========================================================

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

MODEL_NAME = "gemini-2.5-flash"


# ==========================================================
# Database
# ==========================================================

DATABASE_NAME = "citizen_data.db"


# ==========================================================
# App
# ==========================================================

APP_NAME = "CitizenAI"

USER_ID = "demo_user"

SESSION_ID = "demo_session"