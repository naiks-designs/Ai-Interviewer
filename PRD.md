import pypandoc

prd = r"""# Product Requirements Document (PRD)
## AI Interviewer — Python, Groq LLM and Beyond Presence Avatar

**Document version:** 1.0  
**Status:** Initial product specification  
**Product type:** Personal portfolio project / independent software project  
**Not intended as:** A final-year academic project

---

## 1. Product overview

### 1.1 Product summary
AI Interviewer is a Python-based application that helps a job seeker practise an interview for a selected role. The user provides basic details, uploads a PDF resume, chooses an interview mode, and completes an AI-led mock interview. The application uses a Groq-hosted language model to understand the resume, prepare role-relevant questions, conduct the conversation, and evaluate the user's answers. In video mode, a Beyond Presence avatar acts as the interviewer, subject to the provider's available API/SDK and account access.

At the end of the session, the app presents an overall score, category-level feedback, strengths, improvement areas, and suggested next steps.

### 1.2 Product goal
Build a working, easy-to-use interview-practice application that demonstrates:
- Python application development
- LLM integration using Groq
- Resume text extraction and contextual question generation
- Chatbot-style interview flow
- Third-party API integration
- Optional avatar-based video interaction
- Answer evaluation and feedback generation

### 1.3 Intended users
- Students and recent graduates preparing for entry-level roles
- Job seekers practising role-specific interviews
- Users who want feedback before attending a real interview

### 1.4 Problem statement
Candidates often practise with generic questions and receive little structured feedback. This product aims to make practice more relevant by using the candidate's resume and target role to guide the interview, then providing actionable feedback.

---

## 2. User journey

1. The user opens the application.
2. The user enters their name.
3. The user enters the job role they are applying for.
4. The user uploads their resume in PDF format.
5. The application extracts readable text from the PDF and prepares a concise resume context.
6. The user chooses **Text Interview** or **Video Interview**.
7. The application creates an interview based on the target role and resume.
8. The AI interviewer asks one question at a time.
9. The user submits a typed answer or responds through the supported video/voice experience.
10. The application continues until the configured number of questions is completed, or the session is ended.
11. The application evaluates the answers and generates a final report.
12. The user can review the report and optionally start another practice session.

---

## 3. Functional requirements

### FR-01: Candidate details
**Description:** Collect the minimum information required to personalise the session.

**Inputs:**
- Candidate name — required
- Target job role — required

**Acceptance criteria:**
- The user cannot start an interview without a name and target role.
- The entered role is passed into question generation and evaluation.
- Input is validated and trimmed before use.

### FR-02: Resume upload and parsing
**Description:** Allow the user to upload a PDF resume.

**Requirements:**
- Accept PDF files only for the first release.
- Enforce a configurable file-size limit.
- Extract text from the PDF using a Python PDF parsing library.
- Detect an empty or image-only PDF and show a useful error.
- Prepare a compact resume summary or context for the LLM.
- Do not assume that every detail in the resume is true; treat it as candidate-provided information.

**Acceptance criteria:**
- A readable PDF is accepted and its text is extracted.
- Invalid file types are rejected with a clear message.
- If no usable text is found, the user is asked to upload a text-readable PDF.
- The application does not expose the raw resume text to other users.

### FR-03: Interview mode selection
**Description:** Let the user choose the interview experience.

**Modes:**
- **Text Interview:** The AI asks questions in a chat interface; the user types answers.
- **Video Interview:** The AI interviewer is represented by a Beyond Presence avatar, if the required integration is available. The user responds using the supported microphone/audio interaction.

**Acceptance criteria:**
- The user can select either mode before starting.
- Text mode remains usable even if the avatar service is unavailable.
- If video mode cannot initialise, the app explains the issue and offers text mode.

### FR-04: Interview preparation
**Description:** Generate a relevant interview plan from the role and resume.

**Requirements:**
- Use Groq to generate questions based on the target role and extracted resume context.
- Include a balanced mix of:
  - Resume-based questions
  - Role-related technical or domain questions
  - Project and experience questions, where relevant
  - Behavioural questions
- Avoid asking the same question more than once in a session.
- Keep questions appropriate to the seniority level inferred from the user's stated context; do not assume professional experience that is not provided.

**Initial configuration:**
- 8 questions per interview (configurable)
- One question displayed/spoken at a time
- Follow-up questions may be generated when an answer needs clarification

**Acceptance criteria:**
- Questions reflect both the selected role and resume where relevant.
- The app can continue if one question-generation attempt fails by showing a retry option.
- The model's output is validated before it is displayed.

### FR-05: Interview conversation
**Description:** Manage the interview from start to finish.

**Requirements:**
- Present a brief welcome and explain the interview format.
- Ask one question at a time.
- Save each question and the corresponding answer in session state.
- Allow the user to submit an answer and move to the next question.
- Provide a clear progress indicator, such as “Question 3 of 8”.
- Include an end-interview action.
- Handle blank answers, network errors, and interrupted sessions gracefully.

**Text mode:**
- Display the question in the chat.
- Provide a text input for the candidate's answer.
- Display the next question after submission.

**Video mode:**
- Display the avatar/interviewer using the supported Beyond Presence integration.
- Present the current question through the avatar experience.
- Capture the user's response only through the audio/video capabilities actually supported by the chosen integration.
- Convert the response to text for evaluation when transcription is available.
- Show a transcript or confirmation where practical, so the user can check what was understood.

**Important integration constraint:** The exact Beyond Presence SDK/API, authentication method, supported browser flow, audio capture, and usage limits must be confirmed from the provider's current documentation and account. The product should isolate this integration behind an adapter so the rest of the app does not depend on provider-specific code.

### FR-06: Answer evaluation
**Description:** Evaluate the candidate's answers after the interview.

**Evaluation dimensions:**
- Relevance to the question
- Clarity and structure
- Technical or role-related accuracy
- Use of examples and supporting details
- Communication quality, based on the answer text/transcript

**Requirements:**
- Use Groq to evaluate each answer against its question and the target role.
- Use the resume as context, not as proof that an answer is correct.
- Generate short evidence-based feedback.
- Do not reward verbosity alone.
- If an answer is blank or too short to evaluate, state that the evidence is insufficient rather than inventing a score rationale.

**Scoring proposal:**
- Score each dimension from 1 to 5.
- Convert the weighted result to a score out of 100.
- Suggested weights:
  - Relevance: 25%
  - Accuracy: 30%
  - Clarity: 20%
  - Examples/detail: 15%
  - Communication: 10%

The score is a practice aid, not a validated hiring assessment or prediction of whether an employer will select the candidate.

### FR-07: Final report
**Description:** Present a useful summary when the interview ends.

**Report contents:**
- Candidate name and target role
- Interview mode and completion date
- Overall practice score out of 100
- Category-level scores
- Strengths
- Areas to improve
- Question-by-question feedback
- Suggested topics to revise
- A short practice recommendation

**Acceptance criteria:**
- The report is generated only from the recorded session.
- The report distinguishes observed answer quality from missing evidence.
- The user can return to the report after completion during the current app session.
- A download/export option may be added as a later enhancement.

---

## 4. Non-functional requirements

### Performance
- Show a loading state while the resume is parsed or the LLM responds.
- Avoid blocking the entire interface during API calls.
- Set request timeouts and provide retry behaviour.
- Keep prompts and resume context concise to control latency and token usage.

### Reliability
- Text interview must work independently of the avatar provider.
- Handle API rate limits, unavailable services, malformed model output, and network interruptions.
- Validate structured LLM responses before using them.

### Security and privacy
- Keep Groq and Beyond Presence credentials on the server side, in environment variables or a secrets manager.
- Never place secret API keys in browser-side code or a public repository.
- Treat uploaded resumes and interview answers as private personal data.
- Use temporary file storage and delete uploaded files after processing or after a clearly stated retention period.
- Do not log full resumes, API keys, or unnecessary personal information.
- Explain to users which external AI services process their data.
- Provide a clear delete-session option if session data is stored.

### Accessibility and usability
- Use clear labels, readable typography, and visible progress.
- Provide keyboard-friendly controls in text mode.
- Show understandable errors rather than raw stack traces.
- Make text mode a complete alternative to video mode.

### Maintainability
- Separate the user interface, interview logic, LLM service, resume parser, scoring logic, and avatar integration.
- Keep prompts in dedicated files or modules so they can be revised independently.
- Use configuration for model name, question count, score weights, and file limits.

---

## 5. Proposed technical architecture

### 5.1 Suggested stack

| Layer | Proposed technology | Purpose |
|---|---|---|
| Language | Python | Main application logic |
| UI | Streamlit for the first prototype | Forms, chat, progress, report |
| LLM | Groq API | Question generation, follow-ups, evaluation, report |
| Resume parsing | PyMuPDF or pdfplumber | Extract text from PDF |
| Avatar | Beyond Presence API/SDK, subject to access | Animated interviewer experience |
| Validation | Pydantic | Validate structured model responses |
| Configuration | python-dotenv | Load secrets and settings |
| Optional persistence | SQLite | Store session summaries and results |
| Testing | pytest | Unit and integration tests |

The first release can use Streamlit to keep the project focused on Python and the AI workflow. A separate frontend/backend architecture can be introduced later if a more advanced browser-based video experience is needed.

### 5.2 High-level flow

```text
Candidate
   |
   v
Python UI (Streamlit)
   |
   +--> Candidate details and target role
   |
   +--> PDF resume upload
   |       |
   |       v
   |   Resume parser
   |       |
   |       v
   |   Clean resume context
   |
   +--> Interview mode selection
           |
           +--> Text interview UI
           |
           +--> Video interview UI
                    |
                    v
              Beyond Presence adapter
           |
           v
      Interview controller
           |
           v
        Groq service
        |           |
        v           v
   Questions    Answer evaluation
        |           |
        +-----+-----+
              |
              v
        Session state
              |
              v
        Final report
```

### 5.3 Suggested Python project structure

```text
ai_interviewer/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── README.md
│
├── services/
│   ├── groq_service.py
│   ├── resume_parser.py
│   ├── interview_service.py
│   ├── evaluation_service.py
│   └── avatar_service.py
│
├── prompts/
│   ├── question_generation.txt
│   ├── follow_up.txt
│   ├── answer_evaluation.txt
│   └── final_report.txt
│
├── models/
│   ├── interview.py
│   └── evaluation.py
│
├── utils/
│   ├── validation.py
│   └── scoring.py
│
└── tests/
    ├── test_resume_parser.py
    ├── test_scoring.py
    └── test_interview_flow.py
```

This is a proposed structure, not a requirement to create every file in the first development iteration.

---

## 6. LLM and API requirements

### 6.1 Groq integration
The backend should call the Groq API through a dedicated service module.

**Responsibilities:**
- Send the role, relevant resume context, and interview configuration to generate questions.
- Send a question and candidate answer for evaluation.
- Request structured JSON output where supported.
- Validate the response before displaying or storing it.
- Handle timeouts, rate limits, invalid responses, and provider errors.

**Prompting principles:**
- Tell the model to use only the supplied resume details.
- Tell the model not to invent candidate experience, qualifications, or project results.
- Ask for one question at a time during the interview.
- Require concise, constructive feedback.
- Keep evaluation criteria consistent across questions.

**Configuration:**
- Store the API key in `GROQ_API_KEY`.
- Store the selected model in a configurable setting such as `GROQ_MODEL`.
- Confirm the currently available model and free-tier limits when implementing; do not hard-code an assumption that a particular model or quota will remain free.

### 6.2 Beyond Presence integration
Create an `avatar_service.py` adapter with a small, provider-independent interface, for example:
- `initialize_session()`
- `present_question(text)`
- `get_response_or_transcript()`
- `end_session()`

These are application-level interface names; they are not claims about the provider's actual endpoint names.

Before implementation, verify:
- Developer/API access and account eligibility
- Authentication and credential requirements
- Supported SDK or embed method
- Whether the avatar can speak dynamically generated text
- Whether user audio capture and transcription are supported, or need a separate service
- Browser requirements, usage limits, pricing, and consent requirements

If any required capability is unavailable, keep video mode limited to what the provider supports and retain text mode as the reliable MVP path.

### 6.3 Suggested internal data contracts

**Interview question**
```json
{
  "question_id": "q1",
  "question_text": "Tell me about a project where you solved a technical problem.",
  "category": "project",
  "role_relevance": "high"
}
```

**Answer evaluation**
```json
{
  "question_id": "q1",
  "scores": {
    "relevance": 4,
    "accuracy": 3,
    "clarity": 4,
    "examples": 3,
    "communication": 4
  },
  "strengths": ["The answer follows a clear sequence."],
  "improvements": ["Add a specific result or measurable outcome."],
  "feedback": "A concise, constructive explanation."
}
```

These are proposed application data formats. The backend must validate model output and handle missing or invalid fields.

---

## 7. Data model

For the MVP, session data can be held in application session state. If persistence is added, use a small database with the following conceptual records.

### Candidate session
- `session_id`
- `candidate_name`
- `target_role`
- `interview_mode`
- `created_at`
- `completed_at`
- `status`

### Interview question
- `question_id`
- `session_id`
- `question_text`
- `category`
- `sequence_number`

### Candidate answer
- `answer_id`
- `question_id`
- `answer_text` or transcript
- `submitted_at`

### Evaluation
- `evaluation_id`
- `answer_id`
- `relevance_score`
- `accuracy_score`
- `clarity_score`
- `examples_score`
- `communication_score`
- `feedback`
- `strengths`
- `improvements`

Do not store the original resume permanently unless there is a clear user-facing need and an explicit retention policy.

---

## 8. User interface requirements

### Screen 1: Welcome
- Product name and short explanation
- Start interview button
- Brief privacy notice

### Screen 2: Candidate setup
- Name field
- Target role field
- Resume PDF upload
- Resume parsing status and validation messages

### Screen 3: Mode selection
- Text Interview option
- Video Interview option
- Short explanation of each mode
- Clear fallback if avatar service is unavailable

### Screen 4: Interview room
- Interviewer question
- Text answer box or supported avatar/audio interface
- Question progress
- Submit answer button
- End interview button

### Screen 5: Results
- Overall score
- Score breakdown
- Strengths and improvement areas
- Per-question feedback
- Suggested preparation topics
- Start another interview action

---

## 9. MVP scope and exclusions

### Included in MVP
- Candidate name and target role
- PDF resume upload and text extraction
- Text interview
- Groq-powered question generation
- Answer capture
- Groq-powered answer evaluation
- Final score and feedback report
- Basic error handling and privacy-conscious temporary file handling

### Video-mode milestone
- Beyond Presence avatar integration, after API/SDK access and supported interaction capabilities are verified
- Avatar delivery of generated interview questions
- Candidate response capture/transcription only if supported by the selected integration or an explicitly chosen companion service
- Text-mode fallback

### Out of scope for the first release
- Real job applications or employer connections
- Automated hiring decisions or candidate ranking
- Facial emotion analysis, personality detection, or judging appearance
- Live human interviewer functionality
- Multi-user organisation dashboards
- Payment/subscription system
- Guaranteed prediction of real interview outcomes

---

## 10. Acceptance test checklist

- [ ] User can enter a name and target role.
- [ ] User can upload a valid PDF resume.
- [ ] Invalid or unreadable PDFs produce a helpful error.
- [ ] Resume context is used to personalise questions without inventing facts.
- [ ] User can start a text interview.
- [ ] Questions appear one at a time with visible progress.
- [ ] Answers are associated with the correct questions.
- [ ] User can end an interview early.
- [ ] Groq failures are handled without crashing the application.
- [ ] Evaluation returns validated category scores and useful feedback.
- [ ] Final score is calculated consistently from the configured weights.
- [ ] Results are displayed in a readable report.
- [ ] API keys are not exposed in client-side code or committed to Git.
- [ ] Video mode either works through the verified Beyond Presence integration or clearly offers text mode as a fallback.

---

## 11. Development plan

| Phase | Work | Deliverable |
|---|---|---|
| 1. Foundation | Set up Python project, UI, configuration, and environment variables | Application starts locally |
| 2. Resume handling | PDF upload, text extraction, validation | Resume context available |
| 3. Groq connection | API wrapper and question-generation prompt | Role/resume-based questions |
| 4. Text interview | Chat flow, answer capture, progress, session state | Complete text interview |
| 5. Evaluation | Scoring logic, structured evaluation, report | End-of-interview feedback |
| 6. Avatar research/integration | Verify Beyond Presence access and implement adapter | Video-mode prototype, if supported |
| 7. Testing and polish | Error handling, privacy checks, usability tests, README | Portfolio-ready MVP |

**Recommended build order:** Complete the text interview end to end first. Integrate the avatar only after the core interview, answer storage, evaluation, and report are working. This reduces dependency risk and ensures the project remains demonstrable even if avatar access is delayed.

---

## 12. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Beyond Presence access or capabilities differ from expectations | Video mode may be delayed | Verify documentation and account access early; isolate integration behind an adapter |
| Groq rate limits or model availability change | Interview requests may fail | Keep model configurable, handle rate limits, and provide retry/fallback messaging |
| Resume PDF contains little extractable text | Poor personalisation | Detect low-text files and ask for a text-readable PDF |
| LLM produces inconsistent scores | Unreliable feedback | Use a fixed rubric, structured output, validation, and consistent prompts |
| LLM invents details | Misleading questions or feedback | Explicitly constrain prompts to supplied evidence and review outputs |
| Audio capture/transcription is unavailable | Video interview cannot evaluate spoken answers | Confirm capability first; use a supported transcription component only if needed, or retain text mode |

---

## 13. Success criteria

The MVP is considered successful when a new user can:
1. Enter their details and upload a readable resume.
2. Complete a full text interview tailored to their target role.
3. Receive a final score with understandable, question-specific feedback.
4. Use the app without exposing API credentials.
5. Understand any limitations of video/avatar mode.

The video milestone is successful when the verified Beyond Presence integration can present the interview questions reliably and the app can capture or otherwise receive candidate responses through a supported method.

---

## 14. Open decisions before implementation

These items need confirmation during development:
- Which Groq model is currently available and appropriate for the required tasks?
- What exact Beyond Presence API/SDK access is available on the user's account?
- Does the selected avatar workflow support dynamic text, user audio, and transcription, or will a separate component be needed?
- Should interview reports be temporary only, downloadable, or saved in a local database?
- Should the first release use Streamlit, or is a separate frontend required for the video experience?

---

## 15. Product positioning

**Suggested description:**  
“An AI-powered mock interview practice app that uses a candidate's resume and target role to conduct text-based or avatar-led interviews and provide structured, actionable feedback.”

This is an independent Python portfolio project focused on practical LLM and API integration. It is not being specified as a final-year project.
"""

output_path = "/mnt/data/AI_Interviewer_PRD.md"
pypandoc.convert_text(prd, "md", format="md", outputfile=output_path, extra_args=["--standalone"])
print(f"Created: {output_path}")
