import json

from google.genai import types

from app.resume_service import get_client

ROADMAP_PROMPT = """You are a career coach creating a placement-preparation roadmap.

Target role: {target_role}
Skills the student already has: {current_skills}

Respond with ONLY a JSON object with exactly these fields:

- "target_role": the target role (string, echo it back)
- "weeks": an array of week objects, each with:
  - "week_number": integer starting at 1 (produce 4-8 weeks total)
  - "focus": a short string naming that week's focus area
  - "tasks": an array of 2-4 short, concrete task strings for that week
- "priority_skills_to_learn": an array of 3-6 skill strings the student is
  missing for this role, ordered by importance
"""


def generate_roadmap(target_role: str, current_skills: list[str]) -> dict:
    if not target_role.strip():
        raise ValueError("target_role is required")

    client = get_client()
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=ROADMAP_PROMPT.format(
                target_role=target_role,
                current_skills=", ".join(current_skills) if current_skills else "none listed yet",
            ),
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.3,
            ),
        )
    except Exception as e:
        raise RuntimeError(f"Gemini API call failed: {e}")

    try:
        result = json.loads(response.text)
    except (json.JSONDecodeError, TypeError) as e:
        raise RuntimeError(f"Model did not return valid JSON: {e}")

    required_keys = {"target_role", "weeks", "priority_skills_to_learn"}
    if not required_keys.issubset(result.keys()):
        raise RuntimeError(f"Model response missing expected fields: {result.keys()}")

    return result
