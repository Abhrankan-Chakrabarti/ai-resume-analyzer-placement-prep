import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import User, SkillRoadmap, InterviewSession, InterviewMessage
from app.roadmap_service import generate_roadmap
from app.interview_service import start_interview as start_interview_service, get_next_message
from app.schemas import (
    RoadmapRequest, RoadmapOut,
    InterviewStartRequest, InterviewRespondRequest, InterviewTurnOut,
    InterviewSessionOut, InterviewMessageOut,
)

router = APIRouter(prefix="/placement", tags=["placement"])


@router.post("/roadmap", response_model=RoadmapOut)
def create_roadmap(
    payload: RoadmapRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # Pull skills from the user's most recent resume analysis, if any --
    # falls back to an empty list, which the roadmap service handles.
    current_skills: list[str] = []
    if current_user.resume_analyses:
        latest = current_user.resume_analyses[-1]
        if latest.identified_skills:
            current_skills = [s.strip() for s in latest.identified_skills.split(",") if s.strip()]

    try:
        result = generate_roadmap(payload.target_role, current_skills)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=f"Roadmap generation failed: {e}")

    roadmap = SkillRoadmap(
        user_id=current_user.id,
        target_role=result["target_role"],
        roadmap_json=json.dumps(result),
    )
    db.add(roadmap)
    db.commit()
    db.refresh(roadmap)

    return RoadmapOut(
        id=roadmap.id,
        target_role=result["target_role"],
        weeks=result["weeks"],
        priority_skills_to_learn=result["priority_skills_to_learn"],
        created_at=roadmap.created_at,
    )


@router.get("/roadmap/history", response_model=list[RoadmapOut])
def roadmap_history(current_user: User = Depends(get_current_user)):
    out = []
    for r in current_user.skill_roadmaps:
        data = json.loads(r.roadmap_json)
        out.append(RoadmapOut(
            id=r.id,
            target_role=data["target_role"],
            weeks=data["weeks"],
            priority_skills_to_learn=data["priority_skills_to_learn"],
            created_at=r.created_at,
        ))
    return out


@router.post("/interview/start", response_model=InterviewTurnOut)
def start_interview(
    payload: InterviewStartRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not payload.target_role.strip():
        raise HTTPException(status_code=400, detail="target_role is required")

    try:
        first_question = start_interview_service(payload.target_role)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=f"Interview start failed: {e}")

    session = InterviewSession(
        user_id=current_user.id, target_role=payload.target_role, status="in_progress"
    )
    db.add(session)
    db.commit()
    db.refresh(session)

    message = InterviewMessage(session_id=session.id, role="model", content=first_question)
    db.add(message)
    db.commit()
    db.refresh(message)

    return InterviewTurnOut(
        session=InterviewSessionOut.model_validate(session),
        message=InterviewMessageOut.model_validate(message),
        is_complete=False,
    )


@router.post("/interview/{session_id}/respond", response_model=InterviewTurnOut)
def respond_to_interview(
    session_id: int,
    payload: InterviewRespondRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = db.query(InterviewSession).filter(
        InterviewSession.id == session_id, InterviewSession.user_id == current_user.id
    ).first()
    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")
    if session.status == "completed":
        raise HTTPException(status_code=400, detail="This interview session is already complete")
    if not payload.answer.strip():
        raise HTTPException(status_code=400, detail="answer is required")

    candidate_message = InterviewMessage(session_id=session.id, role="user", content=payload.answer)
    db.add(candidate_message)
    db.commit()

    try:
        text, is_final = get_next_message(session.target_role, session.messages)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=f"Interview turn failed: {e}")

    model_message = InterviewMessage(session_id=session.id, role="model", content=text)
    db.add(model_message)

    if is_final:
        session.status = "completed"

    db.commit()
    db.refresh(model_message)
    db.refresh(session)

    return InterviewTurnOut(
        session=InterviewSessionOut.model_validate(session),
        message=InterviewMessageOut.model_validate(model_message),
        is_complete=is_final,
    )


@router.get("/interview/{session_id}", response_model=list[InterviewMessageOut])
def interview_transcript(
    session_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = db.query(InterviewSession).filter(
        InterviewSession.id == session_id, InterviewSession.user_id == current_user.id
    ).first()
    if not session:
        raise HTTPException(status_code=404, detail="Interview session not found")
    return session.messages


@router.get("/interview/history/list", response_model=list[InterviewSessionOut])
def interview_history(current_user: User = Depends(get_current_user)):
    return current_user.interview_sessions
