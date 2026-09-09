from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    resume_analyses = relationship("ResumeAnalysis", back_populates="user")
    interview_sessions = relationship("InterviewSession", back_populates="user")
    skill_roadmaps = relationship("SkillRoadmap", back_populates="user")

    @property
    def latest_resume_score(self):
        if not self.resume_analyses:
            return None
        return self.resume_analyses[-1].ats_score

    @property
    def total_interviews_taken(self):
        return len(self.interview_sessions)

    @property
    def total_identified_skills(self):
        # Dedup skills across all analyses
        skills = set()
        for analysis in self.resume_analyses:
            if analysis.identified_skills:
                skills.update(s.strip() for s in analysis.identified_skills.split(",") if s.strip())
        return len(skills)


class ResumeAnalysis(Base):
    __tablename__ = "resume_analyses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    filename = Column(String, nullable=False)
    ats_score = Column(Float, nullable=True)
    feedback = Column(Text, nullable=True)
    identified_skills = Column(Text, nullable=True)  # comma-separated
    suggested_roles = Column(Text, nullable=True)  # comma-separated
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="resume_analyses")


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    role = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="interview_sessions")


class SkillRoadmap(Base):
    __tablename__ = "skill_roadmaps"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    target_role = Column(String, nullable=False)
    roadmap_json = Column(Text, nullable=False)  # serialized week-by-week plan
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="skill_roadmaps")
