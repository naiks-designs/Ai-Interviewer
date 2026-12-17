from __future__ import annotations

import io

import fitz


class ResumeParseError(ValueError):
    pass


def extract_resume_text(pdf_bytes: bytes) -> str:
    try:
        with fitz.open(stream=pdf_bytes, filetype="pdf") as document:
            pages = [page.get_text("text") or "" for page in document]
    except Exception as exc:
        raise ResumeParseError("This PDF could not be read. It may be damaged or password protected.") from exc

    text = "\n".join(pages)
    text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    if len(text.strip()) < 100:
        raise ResumeParseError("No usable text was found. Please upload a text-readable PDF, not an image-only scan.")

    words = text.split()
    if len(words) > 900:
        text = " ".join(words[:900])
    return text


def build_resume_context(pdf_bytes: bytes) -> str:
    return extract_resume_text(pdf_bytes)
