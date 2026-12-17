import fitz

from ai_interviewer.services.resume_parser import extract_resume_text, ResumeParseError


def make_pdf(text):
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), text)
    result = doc.tobytes()
    doc.close()
    return result


def test_extracts_readable_pdf_text():
    pdf = make_pdf("Software engineer with Python, SQL, APIs, testing, and project experience. " * 3)
    text = extract_resume_text(pdf)
    assert "Software engineer" in text


def test_rejects_image_only_or_empty_pdf():
    pdf = make_pdf("")
    try:
        extract_resume_text(pdf)
    except ResumeParseError:
        assert True
    else:
        raise AssertionError("An empty PDF should be rejected")
