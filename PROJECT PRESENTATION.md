# AI Resume Analyzer & Placement Preparation System

## Title Slide

**MAULANA ABUL KALAM AZAD UNIVERSITY OF TECHNOLOGY, WEST BENGAL**  
**BENGAL INSTITUTE OF TECHNOLOGY**  
Tech Town, Basanti Highway, Bantala, Kolkata-150  
**B.Tech 7th Semester — Project-II (2026–27)**

### AI Resume Analyzer & Placement Preparation System

**Project Members — CSE**

- Abhrankan Chakrabarti — 12100123050
- Aniket Dhar — 12100123055
- Anubhab Kundu — 12100123057
- Ayush Sen — 12100123069
- Anamika Roy — 12100123054

**Project Mentor:** Prof. Debalina Barik, Assistant Professor

---

## 01 / Problem Statement — The Placement Readiness Gap

### ATS Blindness
Coursework may not prepare students to understand how automated resume screening evaluates their resumes.

### Hidden Skill Gaps
Students may not know which skills their resumes communicate or what they need to build for a target role.

### Mentor Bottleneck
Placement cells cannot provide repeated, individualized resume and interview coaching to every student.

**Ad hoc reviews do not scale.** Graduating batches need repeatable, on-demand feedback to prepare confidently for placements.

---

## 02 / Proposed Solution — Three Core AI Modules

### AI Resume Analyzer
- Accepts a PDF resume and extracts its text.
- Provides an estimated ATS compatibility score and section-specific improvement feedback.
- Identifies skills and suggests suitable job roles.

### Skill Roadmap
- Creates a week-by-week preparation plan for a student-selected role.
- Uses skills identified from the student's latest resume analysis as context.

### Mock Interview
- Conducts a role-specific, multi-turn conversational interview.
- Ends with concrete feedback on the candidate's answers.

---

## 03 / Key Objectives — Platform Capabilities

- **Secure user accounts:** JWT-based authentication with bcrypt password hashing.
- **Automated PDF parsing:** Extracts text from uploaded PDF resumes using pypdf.
- **Structured AI inference:** Requests structured JSON from Gemini and checks responses for expected fields.
- **Personalized preparation:** Uses resume skills and the selected role to generate a multi-week roadmap.
- **Interview simulation:** Provides role-tailored questions and concluding feedback.
- **Progress dashboard:** Tracks the latest resume score, completed interviews, and identified skills.

---

## 04 / System Architecture — Three-Tier Client-Server Design

```text
┌─────────────────────────────┐
│ CLIENT TIER                 │
│ Next.js / React             │
│ Authentication, PDF upload, │
│ resume results, roadmap,    │
│ mock interview, dashboard   │
└──────────────┬──────────────┘
               │ HTTP requests (REST) / JSON responses
               ▼
┌─────────────────────────────┐
│ APPLICATION TIER            │
│ FastAPI                     │
│ REST endpoints              │
│ JWT authentication          │
│ bcrypt password hashing     │
│ PDF text extraction (pypdf) │
│ Business logic and prompts  │
└──────────┬───────────┬──────┘
           │           │ prompts / generated content
           ▼           ▼
┌────────────────────┐  ┌────────────────────────┐
│ DATABASE TIER      │  │ EXTERNAL API TIER      │
│ Relational DB      │  │ Google Gemini          │
│ SQLAlchemy         │  │ Resume analysis        │
│ User accounts      │  │ Skill roadmap          │
│ Resume analyses    │  │ Interview questions    │
│ Roadmaps           │  │ and feedback           │
│ Interview history  │  └────────────────────────┘
└────────────────────┘
```

**Workflow:** Next.js client → FastAPI application → SQLAlchemy database and Google Gemini API.

---

## 05 / Module 1 — AI Resume Analyzer Pipeline

1. **PDF upload:** The student submits a resume PDF through the application.
2. **Text extraction:** pypdf extracts available text from the PDF.
3. **Gemini analysis:** The backend sends the resume text with a structured prompt for analysis.
4. **Actionable report:** The application returns an estimated ATS score, resume feedback, identified skills, and suggested roles.

---

## 06 / Modules 2 & 3 — Preparation and Interview Simulation

### Module 02: Skill Roadmap Generator

- **Target role:** The student specifies a desired job profile.
- **Resume context:** The system uses skills identified from the latest resume analysis when available.
- **Weekly plan:** Gemini generates a structured, multi-week plan with focus areas, tasks, and priority skills.

### Module 03: Mock Interview Simulator

- **Role tailoring:** Interview questions are generated for the selected target role.
- **Multi-turn chat:** The student answers questions in a conversational interview flow.
- **Final evaluation:** The interview concludes with an overall assessment and concrete improvement tips.

---

## 07 / Technical Requirements — Technology Stack & Hardware

| Layer | Technologies / role |
|---|---|
| Frontend | Node.js 22+, Next.js, React, Tailwind CSS, TypeScript — client interface and dashboard |
| Backend | Python 3.12+, FastAPI, PyJWT, bcrypt, pypdf — REST API, authentication, and PDF parsing |
| Database | SQLAlchemy with SQLite for development; PostgreSQL or MySQL for production |
| AI | Google Gemini API via the `google-genai` SDK — remote content generation |
| Hardware | No specialized hardware or local GPU required |

---

## 08 / Future Enhancements — Planned Future Scope

- **Job-description-specific ATS matching:** Compare a resume against a specific job description, not only general screening criteria.
- **Scanned PDF OCR:** Extract text from image-based resumes in addition to text-based PDFs.
- **Placement cell analytics:** Provide batch-level readiness dashboards for placement coordinators.

---

## Thank You

### Questions & Feedback Welcome

---

## IEEE References

[1] Google, “Gemini API documentation,” Google AI for Developers. [Online]. Available: https://ai.google.dev/gemini-api/docs

[2] FastAPI, “FastAPI documentation.” [Online]. Available: https://fastapi.tiangolo.com

[3] Vercel, “Next.js documentation.” [Online]. Available: https://nextjs.org/docs

[4] SQLAlchemy, “SQLAlchemy documentation.” [Online]. Available: https://docs.sqlalchemy.org
