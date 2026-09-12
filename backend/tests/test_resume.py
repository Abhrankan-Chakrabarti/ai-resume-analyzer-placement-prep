import io

import pytest


@pytest.fixture()
def valid_pdf_bytes():
    from reportlab.pdfgen import canvas
    buf = io.BytesIO()
    c = canvas.Canvas(buf)
    c.drawString(100, 750, "Jane Doe")
    c.drawString(100, 730, "Python Developer with experience in FastAPI and React")
    c.save()
    return buf.getvalue()


def test_analyze_requires_auth(client, valid_pdf_bytes):
    resp = client.post(
        "/resume/analyze",
        files={"file": ("resume.pdf", io.BytesIO(valid_pdf_bytes), "application/pdf")},
    )
    assert resp.status_code == 401


def test_analyze_rejects_non_pdf(client, auth_headers):
    resp = client.post(
        "/resume/analyze",
        headers=auth_headers,
        files={"file": ("notes.txt", io.BytesIO(b"plain text"), "text/plain")},
    )
    assert resp.status_code == 400


def test_analyze_rejects_malformed_pdf(client, auth_headers):
    """
    Regression test: a genuinely malformed PDF used to raise an unhandled
    pypdf.errors.PdfStreamError (a 500), instead of the clean 400 this
    should produce. Found via this exact test failing during development,
    then fixed by catching pypdf's base PyPdfError in extract_text_from_pdf.
    """
    resp = client.post(
        "/resume/analyze",
        headers=auth_headers,
        files={"file": ("broken.pdf", io.BytesIO(b"%PDF-1.4 not a real pdf"), "application/pdf")},
    )
    assert resp.status_code == 400
    assert "couldn't read this pdf" in resp.json()["detail"].lower()


def test_analyze_fails_gracefully_without_api_key(client, auth_headers, valid_pdf_bytes):
    # No GEMINI_API_KEY is configured in the test environment -- this must
    # fail with a clear 502, not crash the server or return a 500.
    resp = client.post(
        "/resume/analyze",
        headers=auth_headers,
        files={"file": ("resume.pdf", io.BytesIO(valid_pdf_bytes), "application/pdf")},
    )
    assert resp.status_code == 502
    assert "GEMINI_API_KEY" in resp.json()["detail"]

    # Server must still be alive and responsive after that failure.
    health = client.get("/health")
    assert health.status_code == 200


def test_analytics_empty_state(client, auth_headers):
    resp = client.get("/resume/analytics", headers=auth_headers)
    assert resp.status_code == 200
    body = resp.json()
    assert body["latest_resume_score"] is None
    assert body["total_interviews_taken"] == 0
    assert body["total_identified_skills"] == 0


def test_history_empty_state(client, auth_headers):
    resp = client.get("/resume/history", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json() == []
