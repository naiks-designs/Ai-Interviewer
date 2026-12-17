from __future__ import annotations

import json
import re
from typing import Any

from groq import Groq, GroqError

from ai_interviewer.config import settings


class LLMServiceError(RuntimeError):
    pass


class GroqService:
    def __init__(self, api_key: str | None = None, model: str | None = None):
        self.api_key = api_key if api_key is not None else settings.groq_api_key
        self.model = model or settings.groq_model

    def _chat(self, system_prompt: str, user_prompt: str) -> str:
        if not self.api_key:
            raise LLMServiceError("GROQ_API_KEY is not configured. Add it to your environment or .env file.")
        try:
            client = Groq(api_key=self.api_key, timeout=settings.request_timeout_seconds)
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.3,
                response_format={"type": "json_object"},
            )
            content = response.choices[0].message.content
            if not content:
                raise LLMServiceError("The model returned an empty response.")
            return content
        except LLMServiceError:
            raise
        except Exception as exc:
            message = str(exc)
            if "429" in message or "rate" in message.lower():
                raise LLMServiceError("The Groq service rate limit was reached. Wait briefly, then retry.") from exc
            raise LLMServiceError("Groq is unavailable or the request could not be completed. Please retry.") from exc

    @staticmethod
    def _parse_json(content: str) -> Any:
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}|\[.*\]", content, re.DOTALL)
            if not match:
                raise LLMServiceError("The model returned malformed JSON.")
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError as exc:
                raise LLMServiceError("The model returned malformed JSON.") from exc
