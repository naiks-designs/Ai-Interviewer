# AI Interviewer

A Streamlit mock-interview application that personalizes practice from a candidate's resume and target role using Groq. It includes text interview mode, structured answer evaluation, weighted scoring, a final report, and an isolated Beyond Presence adapter.

## Features

- Candidate setup and PDF resume extraction
- Resume-context and role-based question generation
- Text chat interview with progress and early end
- Five-dimension Groq answer evaluation
- Weighted score out of 100
- Question-by-question final report
- Retry and graceful provider error handling
- Beyond Presence fallback until real SDK access is verified

## Setup

```powershell
cd ai_interviewer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add `GROQ_API_KEY` to `.env`. Optionally adjust `GROQ_MODEL`, `QUESTION_COUNT`, `MAX_RESUME_MB`, and `REQUEST_TIMEOUT_SECONDS`.

Run:

```powershell
streamlit run app.py
```

## Testing

```powershell
python -m pytest -q
```

## Privacy

The app keeps uploaded resume bytes in Streamlit session memory and does not permanently save resumes. Session state can be cleared with **Delete session**. Groq and optional avatar credentials must remain server-side in environment variables. The app sends only concise resume context and recorded answers to Groq for the requested interview operations.

## Video mode

Video interview is an adapter-only milestone because the current Beyond Presence API/SDK and account capabilities may differ. Text mode remains fully usable, and video mode always falls back to text if initialization is unavailable.

## Disclaimer

Scores are practice aids, not validated hiring assessments or employment predictions.
