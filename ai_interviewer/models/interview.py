from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class InterviewStatus(str, Enum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ENDED_EARLY = "ended_early"


class InterviewQuestion(BaseModel):
    question_id: str
    question_text: str
    category: str
    role_relevance: str = "medium"


class InterviewAnswer(BaseModel):
    question_id: str
    answer_text: str
    submitted_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class CandidateSession(BaseModel):
    session_id: str = Field(default_factory=lambda: str(uuid4()))
    candidate_name: str
    target_role: str
    interview_mode: str
    resume_context: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: datetime | None = None
    status: InterviewStatus = InterviewStatus.IN_PROGRESS
    questions: list[InterviewQuestion] = Field(default_factory=list)
    answers: list[InterviewAnswer] = Field(default_factory=list)

    @field_validator("candidate_name", "target_role", mode="before")
    @classmethod
    def trim_required_text(cls, value: str) -> str:
        if not isinstance(value, str):
            raise ValueError("A text value is required")
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be blank")
        return value
