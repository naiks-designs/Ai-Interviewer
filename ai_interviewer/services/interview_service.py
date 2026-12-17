from __future__ import annotations

from pathlib import Path

from pydantic import ValidationError

from ai_interviewer.config import settings
from ai_interviewer.models.interview import InterviewQuestion
from ai_interviewer.services.groq_service import GroqService, LLMServiceError


PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"


class InterviewService:
    def __init__(self, groq_service: GroqService | None = None):
        self.groq = groq_service or GroqService()

    def generate_questions(self, target_role: str, resume_context: str, count: int | None = None) -> list[InterviewQuestion]:
        count = count or settings.question_count
        system_prompt = (PROMPTS_DIR / "question_generation.txt").read_text(encoding="utf-8")
        user_prompt = (
            f"Target job role: {target_role}\n\n"
            f"Candidate-provided resume context:\n{resume_context[:6000]}\n\n"
            f"Generate exactly {count} interview questions."
        )
        content = self.groq._chat(system_prompt, user_prompt)
        data = self.groq._parse_json(content)
        if not isinstance(data, dict) or not isinstance(data.get("questions"), list):
            raise LLMServiceError("The question response did not contain a valid question list.")

        questions: list[InterviewQuestion] = []
        seen: set[str] = set()
        for index, item in enumerate(data["questions"][:count], start=1):
            if not isinstance(item, dict):
                continue
            text = str(item.get("question_text", "")).strip()
            key = text.lower()
            if not text or key in seen:
                continue
            try:
                questions.append(InterviewQuestion(
                    question_id=str(item.get("question_id") or f"q{index}"),
                    question_text=text,
                    category=str(item.get("category") or "general")[:50],
                    role_relevance=str(item.get("role_relevance") or "medium")[:20],
                ))
                seen.add(key)
            except ValidationError:
                continue

        if not questions:
            raise LLMServiceError("No valid questions could be generated. Please retry.")
        if len(questions) < count:
            # Return validated questions rather than malformed model output.
            return questions
        return questions

    def generate_follow_up(self, target_role: str, question: str, answer: str) -> str | None:
        system_prompt = (PROMPTS_DIR / "follow_up.txt").read_text(encoding="utf-8")
        user_prompt = f"Role: {target_role}\nQuestion: {question}\nAnswer: {answer[:3000]}"
        content = self.groq._chat(system_prompt, user_prompt)
        data = self.groq._parse_json(content)
        follow_up = data.get("follow_up") if isinstance(data, dict) else None
        if isinstance(follow_up, str):
            text = follow_up.strip()
            return text if text and text.lower() != "none" else None
        return None
