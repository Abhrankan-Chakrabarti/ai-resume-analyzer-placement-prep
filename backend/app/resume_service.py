import json

from google import genai
from google.genai import types
from pypdf import PdfReader
from pypdf.errors import PyPdfError

from app.config import settings

_client = None


def get_client() -> genai.Client:
    global _client
    if _client is None:
        if not settings.gemini_api_key:
            raise RuntimeError(
                "GEMINI_API_KEY is not set. Add it to your .env file -- "
                "see README for how to get one."
            )
        _client = genai.Client(api_key=settings.gemini_api_key)
    return _client


def extract_text_from_pdf(file_bytes: bytes) -> str:
    import io
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        text_parts = [page.extract_text() or "" for page in reader.pages]
    except PyPdfError as e:
        raise ValueError(f"Couldn't read this PDF -- it may be corrupted, malformed, or password-protected: {e}")
    return "\n".join(text_parts).strip()


ANALYSIS_PROMPT = """You are an ATS (Applicant Tracking System) resume reviewer.
Given the resume text below, respond with ONLY a JSON object with exactly
these fields:

- "ats_score": a number from 0 to 100 estimating how well this resume would
  pass automated ATS screening
- "feedback": a short paragraph (3-5 sentences) with concrete, specific
  section-by-section improvement suggestions
- "identified_skills": an array of skill strings found in the resume
  (e.g. ["Python", "React", "SQL"])
- "suggested_roles": an array of 2-4 job title strings this resume is a
  reasonable fit for (e.g. ["Backend Developer", "ML Engineer"])

Resume text:
---
{resume_text}
---
"""


def analyze_resume(resume_text: str) -> dict:
    if not resume_text.strip():
        raise ValueError("No extractable text found in this PDF (it may be a scanned image).")

    client = get_client()
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=ANALYSIS_PROMPT.format(resume_text=resume_text[:15000]),  # keep prompt bounded
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2,
            ),
        )
    except Exception as e:
        raise RuntimeError(f"Gemini API call failed: {e}")

    try:
        result = json.loads(response.text)
    except (json.JSONDecodeError, TypeError) as e:
        raise RuntimeError(f"Model did not return valid JSON: {e}")

    required_keys = {"ats_score", "feedback", "identified_skills", "suggested_roles"}
    if not required_keys.issubset(result.keys()):
        raise RuntimeError(f"Model response missing expected fields: {result.keys()}")

    return result
