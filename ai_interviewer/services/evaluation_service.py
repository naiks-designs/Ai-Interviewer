from __future__ import annotations

from pathlib import Path

from pydantic import ValidationError

from ai_interviewer.models.evaluation import AnswerEvaluation, FinalReport
from ai_interviewer.services.groq_service import GroqService, LLMServiceError
from ai_interviewer.utils.scoring import calculate_category_scores, calculate_overall_score


PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"


class EvaluationService:
    def __init__(self, groq_service: GroqService | None = None):
        self.groq = groq_service or GroqService()

    def evaluate_answer(self, question_id: str, question_text: str, answer_text: str, target_role: str, resume_context: str) -> AnswerEvaluation:
        if len(answer_text.strip()) < 20:
            scores = {"relevance": 1, "accuracy": 1, "clarity": 1, "examples": 1, "communication": 1}
            return AnswerEvaluation(
                question_id=question_id,
                scores=scores,
                strengths=[],
                improvements=["Provide a more complete answer with specific evidence."],
                feedback="Evidence is insufficient to evaluate this answer. No detailed score rationale can be established.",
            )

        system_prompt = (PROMPTS_DIR / "answer_evaluation.txt").read_text(encoding="utf-8")
        user_prompt = (
            f"Target role: {target_role}\n\n"
            f"Candidate-provided resume context: {resume_context[:4000]}\n\n"
            f"Question ID: {question_id}\nQuestion: {question_text}\n"
            f"Candidate answer: {answer_text[:4000]}"
        )
        content = self.groq._chat(system_prompt, user_prompt)
        data = self.groq._parse_json(content)
        if not isinstance(data, dict):
            raise LLMServiceError("The answer evaluation response was not valid JSON.")
        try:
            data["question_id"] = question_id
            return AnswerEvaluation.model_validate(data)
        except ValidationError as exc:
            raise LLMServiceError("The answer evaluation returned invalid category scores or fields.") from exc

    def build_report(self, candidate_name: str, target_role: str, interview_mode: str, completion_date, evaluations: list[AnswerEvaluation], questions: list) -> FinalReport:
        system_prompt = (PROMPTS_DIR / "final_report.txt").read_text(encoding="utf-8")
        question_feedback = []
        strengths: list[str] = []
        improvements: list[str] = []
        all_topics: list[str] = []

        for evaluation in evaluations:
            question = next((q for q in questions if q.question_id == evaluation.question_id), None)
            question_feedback.append({
                "question_id": evaluation.question_id,
                "question_text": question.question_text if question else "Interview question",
                "feedback": evaluation.feedback,
                "strengths": evaluation.strengths,
                "improvements": evaluation.improvements,
            })
            strengths.extend(evaluation.strengths)
            improvements.extend(evaluation.improvements)

        data = None
        if not self.groq.api_key:
            data = None
        else:
            try:
                user_prompt = (
                    f"Candidate: {candidate_name}\nRole: {target_role}\nMode: {interview_mode}\n"
                    f"Question feedback: {question_feedback}\nCategory scores: {calculate_category_scores(evaluations)}"
                )
                content = self.groq._chat(system_prompt, user_prompt)
                parsed = self.groq._parse_json(content)
                if isinstance(parsed, dict):
                    data = parsed
            except LLMServiceError:
                data = None

        # Keep a useful report even when the optional summary model call fails.
        unique = lambda values: list(dict.fromkeys(v for v in values if v))
        report_strengths = unique(strengths)
        report_improvements = unique(improvements)
        return FinalReport(
            candidate_name=candidate_name,
            target_role=target_role,
            interview_mode=interview_mode,
            completion_date=completion_date,
            overall_score=calculate_overall_score(evaluations),
            category_scores=calculate_category_scores(evaluations),
            strengths=unique(data.get("strengths", []) if data else report_strengths)[:5],
            improvements=unique(data.get("improvements", []) if data else report_improvements)[:5],
            question_feedback=question_feedback,
            suggested_topics=unique(data.get("suggested_topics", []) if data else report_improvements)[:8],
            practice_recommendation=(data.get("practice_recommendation") if data else None) or "Practise 3–5 high-value answers, focus on one improvement at a time, and repeat this interview.",
        )
