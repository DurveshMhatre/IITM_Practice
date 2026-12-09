"""Central configuration for the IITM Mastery Dashboard backend.

Every value can be overridden with an environment variable so the same code
runs unchanged on another machine.
"""
from __future__ import annotations

import os
from datetime import date

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Optional: load variables from backend/.env when python-dotenv is installed.
# Copy .env.example to .env and fill in your values.
try:
    from dotenv import load_dotenv

    load_dotenv(os.path.join(BASE_DIR, ".env"))
    # Fallback: if a user placed GROQ_API_KEY in frontend/.env, still pick it up.
    if not os.getenv("GROQ_API_KEY"):
        load_dotenv(os.path.join(os.path.dirname(BASE_DIR), "frontend", ".env"))
except Exception:  # pragma: no cover - dotenv is optional
    pass

# Neon / managed Postgres connection string. When set, it takes precedence over
# the local SQLite file. Neon's "pooled" or "direct" connection string both work.
DATABASE_URL = (os.getenv("DATABASE_URL") or os.getenv("POSTGRES_URL") or "").strip()

# Local SQLite fallback used when DATABASE_URL is not set.
DB_PATH = os.getenv("IITM_DB_PATH", os.path.join(BASE_DIR, "data", "iitm_mastery.db"))

# Answer checking
ANSWER_TOLERANCE = float(os.getenv("IITM_ANSWER_TOLERANCE", "1e-4"))

# Optional Groq AI tutor. Leave GROQ_API_KEY unset to keep the feature disabled.
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
GROQ_URL = os.getenv("GROQ_URL", "https://api.groq.com/openai/v1/chat/completions")

# Exam countdown dates (ISO). Override from Settings or env vars.
def _exam_date(env_name: str, default: str) -> date:
    raw = os.getenv(env_name, default)
    try:
        return date.fromisoformat(raw)
    except ValueError:
        return date.fromisoformat(default)


EXAM_DATES: dict[str, date] = {
    "Quiz 1": _exam_date("IITM_QUIZ1_DATE", "2027-01-24"),
    "Quiz 2": _exam_date("IITM_QUIZ2_DATE", "2027-03-07"),
    "End Term": _exam_date("IITM_ENDTERM_DATE", "2027-04-25"),
}

CORS_ORIGINS = [
    origin.strip().rstrip("/")
    for origin in os.getenv(
        "IITM_CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173,http://127.0.0.1:4173",
    ).split(",")
    if origin.strip().rstrip("/")
]

# Weekly target used by the dashboard's daily counter.
DAILY_QUESTION_TARGET = int(os.getenv("IITM_DAILY_TARGET", "20"))
