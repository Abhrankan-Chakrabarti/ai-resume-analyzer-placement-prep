from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import User, ResumeAnalysis
from app.resume_service import extract_text_from_pdf, analyze_resume
from app.schemas import ResumeAnalysisOut, UserAnalytics

router = APIRouter(prefix="/resume", tags=["resume"])


@router.post("/analyze", response_model=ResumeAnalysisOut)
async def analyze(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    file_bytes = await file.read()
    try:
        text = extract_text_from_pdf(file_bytes)
        result = analyze_resume(text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=f"Resume analysis failed: {e}")

    analysis = ResumeAnalysis(
        user_id=current_user.id,
        filename=file.filename,
        ats_score=result["ats_score"],
        feedback=result["feedback"],
        identified_skills=", ".join(result["identified_skills"]),
        suggested_roles=", ".join(result["suggested_roles"]),
    )
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis


@router.get("/history", response_model=list[ResumeAnalysisOut])
def history(current_user: User = Depends(get_current_user)):
    return current_user.resume_analyses


@router.get("/analytics", response_model=UserAnalytics)
def analytics(current_user: User = Depends(get_current_user)):
    return UserAnalytics(
        email=current_user.email,
        latest_resume_score=current_user.latest_resume_score,
        total_interviews_taken=current_user.total_interviews_taken,
        total_identified_skills=current_user.total_identified_skills,
    )
