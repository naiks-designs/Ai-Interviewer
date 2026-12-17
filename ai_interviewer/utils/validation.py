from __future__ import annotations

from ai_interviewer.config import settings


def validate_trimmed_text(value: str, label: str) -> str:
    trimmed = value.strip()
    if not trimmed:
        raise ValueError(f"{label} is required.")
    return trimmed


def validate_pdf_upload(filename: str, size_bytes: int, mime_type: str | None = None) -> None:
    if not filename.lower().endswith(".pdf"):
        raise ValueError("Only PDF resume files are accepted.")
    max_bytes = settings.max_resume_mb * 1024 * 1024
    if size_bytes <= 0:
        raise ValueError("The uploaded PDF is empty.")
    if size_bytes > max_bytes:
        raise ValueError(f"The PDF exceeds the {settings.max_resume_mb} MB file-size limit.")
    if mime_type and mime_type not in {"application/pdf", "application/x-pdf"}:
        raise ValueError("The uploaded file does not appear to be a PDF.")
