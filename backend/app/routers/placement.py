import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import User, SkillRoadmap
from app.roadmap_service import generate_roadmap
from app.schemas import RoadmapRequest, RoadmapOut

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
