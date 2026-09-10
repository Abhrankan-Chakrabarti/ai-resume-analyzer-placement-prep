const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface Analytics {
  email: string;
  latest_resume_score: number | null;
  total_interviews_taken: number;
  total_identified_skills: number;
}

export interface ResumeAnalysis {
  id: number;
  filename: string;
  ats_score: number | null;
  feedback: string | null;
  identified_skills: string | null;
  suggested_roles: string | null;
  created_at: string;
}

export interface RoadmapWeek {
  week_number: number;
  focus: string;
  tasks: string[];
}

export interface Roadmap {
  id: number;
  target_role: string;
  weeks: RoadmapWeek[];
  priority_skills_to_learn: string[];
  created_at: string;
}

export interface InterviewMessage {
  role: "user" | "model";
  content: string;
  created_at: string;
}

export interface InterviewSession {
  id: number;
  target_role: string;
  status: "in_progress" | "completed";
  created_at: string;
}

export interface InterviewTurn {
  session: InterviewSession;
  message: InterviewMessage;
  is_complete: boolean;
}

class ApiError extends Error {
  status: number;
  constructor(message: string, status: number) {
    super(message);
    this.status = status;
  }
}

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    let detail = res.statusText;
    try {
      const body = await res.json();
      detail = body.detail || detail;
    } catch {
      // response wasn't JSON, fall back to statusText
    }
    throw new ApiError(detail, res.status);
  }
  return res.json();
}

export async function register(email: string, password: string) {
  const res = await fetch(`${API_URL}/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  return handleResponse<{ access_token: string; token_type: string }>(res);
}

export async function login(email: string, password: string) {
  const body = new URLSearchParams();
  body.set("username", email);
  body.set("password", password);
  const res = await fetch(`${API_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body,
  });
  return handleResponse<{ access_token: string; token_type: string }>(res);
}

export async function getAnalytics(token: string) {
  const res = await fetch(`${API_URL}/resume/analytics`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return handleResponse<Analytics>(res);
}

export async function getResumeHistory(token: string) {
  const res = await fetch(`${API_URL}/resume/history`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  return handleResponse<ResumeAnalysis[]>(res);
}

export async function analyzeResume(token: string, file: File) {
  const formData = new FormData();
  formData.append("file", file);
  const res = await fetch(`${API_URL}/resume/analyze`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` },
    body: formData,
  });
  return handleResponse<ResumeAnalysis>(res);
}

export async function generateRoadmap(token: string, targetRole: string) {
  const res = await fetch(`${API_URL}/placement/roadmap`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ target_role: targetRole }),
  });
  return handleResponse<Roadmap>(res);
}

export async function startInterview(token: string, targetRole: string) {
  const res = await fetch(`${API_URL}/placement/interview/start`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ target_role: targetRole }),
  });
  return handleResponse<InterviewTurn>(res);
}

export async function respondToInterview(token: string, sessionId: number, answer: string) {
  const res = await fetch(`${API_URL}/placement/interview/${sessionId}/respond`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ answer }),
  });
  return handleResponse<InterviewTurn>(res);
}

export { ApiError };
