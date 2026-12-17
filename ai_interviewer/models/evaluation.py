from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class AnswerEvaluation(BaseModel):
    question_id: str
    scores: dict[str, int]
    strengths: list[str] = Field(default_factory=list)
    improvements: list[str] = Field(default_factory=list)
    feedback: str

    @field_validator("scores")
    @classmethod
    def validate_scores(cls, scores: dict[str, int]) -> dict[str, int]:
        required = {"relevance", "accuracy", "clarity", "examples", "communication"}
        if set(scores) != required:
            raise ValueError("All five evaluation dimensions are required")
        if any(not isinstance(value, int) or isinstance(value, bool) or not 1 <= value <= 5 for value in scores.values()):
            raise ValueError("Scores must be integers from 1 to 5")
        return scores


class FinalReport(BaseModel):
    candidate_name: str
    target_role: str
    interview_mode: str
    completion_date: datetime
    overall_score: int
    category_scores: dict[str, float]
    strengths: list[str]
    improvements: list[str]
    question_feedback: list[dict]
    suggested_topics: list[str]
    practice_recommendation: str
