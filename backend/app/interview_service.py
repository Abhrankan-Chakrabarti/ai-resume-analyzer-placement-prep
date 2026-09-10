from google.genai import types

from app.resume_service import get_client

MAX_QUESTIONS = 5

SYSTEM_INSTRUCTION_TEMPLATE = """You are conducting a mock job interview for the role of
{target_role}. Ask one interview question at a time, tailored to this role.
After the candidate answers, briefly acknowledge their answer (1-2 sentences)
then ask the next question. Keep each of your messages short and focused --
this is a back-and-forth interview, not an essay.

After {max_questions} candidate answers total, instead of asking another
question, give final feedback: 2-3 sentences of overall assessment plus 2-3
concrete tips for improvement. Prefix that final message with "FEEDBACK:" so
it can be detected programmatically. Do not ask a question after giving
feedback.
"""


def _history_to_contents(messages: list) -> list[types.Content]:
    """Reconstructs Gemini conversation history from DB-stored messages.

    This is deliberately stateless per-request rather than using the SDK's
    client.chats.create() helper, which holds conversation state only in
    that Python process's memory -- it would not survive across separate
    HTTP requests or a server restart. Rebuilding history from the database
    on every turn is the correct pattern for a REST backend.
    """
    return [
        types.Content(role=m.role, parts=[types.Part.from_text(text=m.content)])
        for m in messages
    ]


def start_interview(target_role: str) -> str:
    """Returns the interviewer's opening question."""
    client = get_client()
    kickoff = [types.Content(
        role="user",
        parts=[types.Part.from_text(text="Begin the interview.")],
    )]
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=kickoff,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION_TEMPLATE.format(
                    target_role=target_role, max_questions=MAX_QUESTIONS
                ),
                temperature=0.6,
            ),
        )
    except Exception as e:
        raise RuntimeError(f"Gemini API call failed: {e}")
    return response.text.strip()


def get_next_message(target_role: str, history: list) -> tuple[str, bool]:
    """
    Given the conversation so far (DB-stored InterviewMessage objects),
    returns (next_message_text, is_final_feedback).
    """
    client = get_client()
    contents = _history_to_contents(history)

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION_TEMPLATE.format(
                    target_role=target_role, max_questions=MAX_QUESTIONS
                ),
                temperature=0.6,
            ),
        )
    except Exception as e:
        raise RuntimeError(f"Gemini API call failed: {e}")

    text = response.text.strip()
    is_final = text.startswith("FEEDBACK:")
    return text, is_final
