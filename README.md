# AI Resume Analyzer & Placement Preparation System 🚀

An intelligent, automated platform designed for final-year students to bridge the gap between academic preparation and industry demands. This system parses resumes, evaluates ATS compatibility, maps skills to career paths, and provides AI-driven mock interviews alongside customized learning roadmaps.

## ✨ Key Features

- **🔒 Secure Authentication:** Clean landing page with secure user registration and login.
- **📄 AI Resume Analyzer (Button 1):** Upload resumes in PDF format to receive instant ATS scores, section-by-section improvement tips, and domain-specific job suggestions (e.g., ML Engineer, Full-Stack Developer).
- **🗣️ Placement Prep Engine (Button 2):** Launch interactive, role-specific mock interviews and request comprehensive week-by-week skill roadmaps.
- **📊 Dynamic User Analytics:** A top-right profile card tracking live metrics: Resume Score, Mock Interviews Taken, and Total Identified Skills.

## 🛠️ Tech Stack

- **Frontend:** React.js / Next.js, Tailwind CSS
- **Backend:** Python (FastAPI / Flask)
- **AI/NLP:** Google Gemini API / OpenAI API, PyPDF
- **Database:** PostgreSQL / MySQL / MongoDB

## 🚀 Getting Started

### Backend Setup
1. Navigate to the backend folder:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file and add your credentials:
   ```env
   DATABASE_URL=your_database_url
   GEMINI_API_KEY=your_gemini_api_key
   JWT_SECRET=your_jwt_secret_key
   ```
5. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup
1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```
2. Install packages:
   ```bash
   npm install
   ```
3. Start the local development server:
   ```bash
   npm run dev
   ```

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
