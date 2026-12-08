# AI Resume Analyzer & Placement Preparation System

## Title Slide

**MAULANA ABUL KALAM AZAD UNIVERSITY OF TECHNOLOGY, WEST BENGAL**  
**BENGAL INSTITUTE OF TECHNOLOGY**  
Tech Town, Basanti Highway, Bantala, Kolkata-150  
**B.Tech 7th Semester — Project-II (2026–27)**

### AI Resume Analyzer & Placement Preparation System

**Under the guidance of**  
Prof. Debalina Barik  
Assistant Professor, Department of CSE & IT

---

## Group Details

| Roll No. | Name | Stream |
|---|---|---|
| 12100123050 | Abhrankan Chakrabarti | CSE |
| 12100123055 | Aniket Dhar | CSE |
| 12100123057 | Anubhab Kundu | CSE |
| 12100123069 | Ayush Sen | CSE |
| 12100123054 | Anamika Roy | CSE |

---

## Introduction

- Placement preparation often depends on limited, one-to-one feedback from mentors and placement coordinators.
- Students need practical guidance on resume quality, role-specific skills, and interview readiness.
- This project provides an integrated web application for repeatable, on-demand placement preparation.
- The platform combines PDF resume analysis, personalized skill roadmaps, and conversational mock interviews.
- A personal dashboard summarizes a user's latest resume score, completed interviews, and identified skills.

---

## Problem Statement

- Students may not know whether their resumes clearly communicate their skills or are structured for automated screening.
- Generic preparation resources do not account for a student's current skills or chosen career role.
- Access to repeated, individualized interview practice and constructive feedback is limited.
- Manual review and coaching are difficult to scale consistently across a graduating cohort.
- The project addresses these needs with a single authenticated system that offers automated, role-oriented feedback.

---

## Objectives

- Provide secure user registration and login using token-based authentication.
- Accept PDF resumes, extract their text, and return an estimated ATS compatibility score.
- Identify resume skills and suitable job roles, and provide concrete resume-improvement feedback.
- Generate a week-by-week preparation roadmap for a selected role, informed by identified skills.
- Conduct a multi-turn mock interview for a selected role and provide final improvement feedback.
- Store user results and display a concise progress summary on the dashboard.

---

## Literature Review

- **Generative AI services:** Gemini API documentation describes the model service used by this project to generate resume analysis, role-specific preparation plans, and interview questions and feedback [1].
- **Web application frameworks:** FastAPI and Next.js documentation describe the backend API and frontend framework used to build the client-server application [2], [3].
- **Data persistence:** SQLAlchemy documentation covers the ORM used to persist user accounts, resume analyses, roadmaps, and interview transcripts in a relational database [4].
- **Project contribution:** These components are integrated into one student-facing system for resume analysis, personalized placement preparation, and progress tracking.

---

## Methodology

1. **User authentication:** A user registers or logs in; the backend verifies credentials and issues a JWT access token.
2. **Resume analysis:** The authenticated user uploads a PDF. The backend extracts its text with pypdf and sends the text to Gemini for structured analysis.
3. **Results and persistence:** The application returns an estimated ATS score, feedback, identified skills, and suggested roles, then stores the analysis for the user's history and dashboard.
4. **Skill roadmap:** The user chooses a target role. The backend combines it with skills from the latest resume analysis and requests a multi-week plan from Gemini.
5. **Mock interview:** The user starts a role-specific interview and answers up to five questions in turn. Conversation history is retained, and Gemini supplies final feedback.
6. **Progress tracking:** The dashboard displays the latest resume score, completed interview count, and total distinct identified skills.

**Technologies:** Python 3.12+, FastAPI, SQLAlchemy, PyJWT, bcrypt, pypdf, Google Gemini API via the `google-genai` SDK, Node.js 22+, Next.js, React, Tailwind CSS, and TypeScript. No specialized hardware is required; Gemini inference uses a remote API.

---

## System Architecture / Workflow

```text
┌────────────────────────────┐
│ CLIENT TIER                │
│ Next.js / React            │
│ Authentication, PDF upload,│
│ roadmap, interview,        │
│ dashboard interfaces       │
└──────────────┬─────────────┘
               │ REST requests / JSON responses
               ▼
┌────────────────────────────┐
│ APPLICATION TIER           │
│ FastAPI                    │
│ REST endpoints, JWT auth,  │
│ bcrypt password hashing,   │
│ PDF text extraction,       │
│ business logic, Gemini API │
│ prompt construction        │
└──────────┬───────────┬─────┘
           │           │ prompts / generated content
           ▼           ▼
┌───────────────────┐  ┌────────────────────────┐
│ DATABASE TIER     │  │ EXTERNAL API TIER      │
│ Relational DB     │  │ Google Gemini          │
│ SQLAlchemy        │  │ Resume analysis,       │
│ Users, analyses,  │  │ roadmap generation,    │
│ roadmaps,         │  │ interview questions    │
│ interview history │  │ and feedback           │
└───────────────────┘  └────────────────────────┘
```

- The client communicates with the FastAPI application through REST requests and JSON responses.
- The application tier handles authentication, PDF text extraction, and business logic, and uses SQLAlchemy to store and retrieve data.
- The relational database stores user accounts, resume scores and analyses, roadmaps, and interview transcripts.
- The external Gemini API generates resume analysis, skill roadmaps, interview questions, and feedback.

---

## Conclusion and Future Work

- The project delivers a unified workflow for resume review, role-specific preparation planning, mock interviews, and progress tracking.
- It aims to make placement guidance more accessible and repeatable; AI-generated scores and feedback should be treated as guidance, not guarantees of ATS performance or hiring outcomes.
- **Future work:** validate feedback quality with students and placement mentors; improve support for scanned/image-only resumes; add richer progress history and user controls; evaluate generated content for consistency, fairness, and usefulness; and deploy with production-grade database, secrets management, and monitoring.

---

## References

[1] Google, “Gemini API documentation,” Google AI for Developers. [Online]. Available: https://ai.google.dev/gemini-api/docs

[2] FastAPI, “FastAPI documentation.” [Online]. Available: https://fastapi.tiangolo.com

[3] Vercel, “Next.js documentation.” [Online]. Available: https://nextjs.org/docs

[4] SQLAlchemy, “SQLAlchemy documentation.” [Online]. Available: https://docs.sqlalchemy.org
