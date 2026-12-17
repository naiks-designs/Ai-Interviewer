from ai_interviewer.models.interview import CandidateSession, InterviewAnswer, InterviewQuestion


def test_answers_are_associated_with_correct_question():
    session = CandidateSession(
        candidate_name="Alex",
        target_role="Python Developer",
        interview_mode="Text",
        resume_context="Candidate resume context",
        questions=[InterviewQuestion(question_id="q1", question_text="Explain Python decorators.", category="technical")],
    )
    session.answers.append(InterviewAnswer(question_id="q1", answer_text="A decorator wraps another function."))
    assert session.answers[0].question_id == session.questions[0].question_id


def test_candidate_fields_are_trimmed():
    session = CandidateSession(candidate_name="  Alex  ", target_role="  Backend Engineer ", interview_mode="Text", resume_context="Context")
    assert session.candidate_name == "Alex"
    assert session.target_role == "Backend Engineer"
