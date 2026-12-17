from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    groq_model: str = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    question_count: int = int(os.getenv("QUESTION_COUNT", "8"))
    max_resume_mb: int = int(os.getenv("MAX_RESUME_MB", "5"))
    request_timeout_seconds: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "45"))


settings = Settings()

SCORE_WEIGHTS = {
    "relevance": 0.25,
    "accuracy": 0.30,
    "clarity": 0.20,
    "examples": 0.15,
    "communication": 0.10,
}
