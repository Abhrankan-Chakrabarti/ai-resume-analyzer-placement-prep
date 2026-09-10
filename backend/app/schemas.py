from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserAnalytics(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    email: str
    latest_resume_score: Optional[float] = None
    total_interviews_taken: int
    total_identified_skills: int


class ResumeAnalysisOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    filename: str
    ats_score: Optional[float]
    feedback: Optional[str]
    identified_skills: Optional[str]
    suggested_roles: Optional[str]
    created_at: datetime


class RoadmapRequest(BaseModel):
    target_role: str


class RoadmapWeek(BaseModel):
    week_number: int
    focus: str
    tasks: list[str]


class RoadmapOut(BaseModel):
    id: int
    target_role: str
    weeks: list[RoadmapWeek]
    priority_skills_to_learn: list[str]
    created_at: datetime


class InterviewStartRequest(BaseModel):
    target_role: str


class InterviewRespondRequest(BaseModel):
    answer: str


class InterviewMessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    role: str
    content: str
    created_at: datetime


class InterviewSessionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    target_role: str
    status: str
    created_at: datetime


class InterviewTurnOut(BaseModel):
    session: InterviewSessionOut
    message: InterviewMessageOut
    is_complete: bool
