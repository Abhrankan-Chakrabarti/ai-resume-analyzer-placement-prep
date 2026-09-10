"use client";

import { useState } from "react";
import { useAuth } from "@/lib/auth-context";
import {
  generateRoadmap, Roadmap,
  startInterview, respondToInterview, InterviewMessage,
  ApiError,
} from "@/lib/api";

export default function PlacementPrepPage() {
  const { token } = useAuth();

  // Roadmap state
  const [targetRole, setTargetRole] = useState("");
  const [roadmap, setRoadmap] = useState<Roadmap | null>(null);
  const [roadmapError, setRoadmapError] = useState<string | null>(null);
  const [isGeneratingRoadmap, setIsGeneratingRoadmap] = useState(false);

  // Interview state
  const [interviewRole, setInterviewRole] = useState("");
  const [sessionId, setSessionId] = useState<number | null>(null);
  const [messages, setMessages] = useState<InterviewMessage[]>([]);
  const [answer, setAnswer] = useState("");
  const [isComplete, setIsComplete] = useState(false);
  const [interviewError, setInterviewError] = useState<string | null>(null);
  const [isInterviewBusy, setIsInterviewBusy] = useState(false);

  async function handleGenerateRoadmap(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !targetRole.trim()) return;
    setRoadmapError(null);
    setRoadmap(null);
    setIsGeneratingRoadmap(true);
    try {
      const result = await generateRoadmap(token, targetRole.trim());
      setRoadmap(result);
    } catch (err) {
      setRoadmapError(err instanceof ApiError ? err.message : "Roadmap generation failed. Please try again.");
    } finally {
      setIsGeneratingRoadmap(false);
    }
  }

  async function handleStartInterview(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !interviewRole.trim()) return;
    setInterviewError(null);
    setIsInterviewBusy(true);
    try {
      const turn = await startInterview(token, interviewRole.trim());
      setSessionId(turn.session.id);
      setMessages([turn.message]);
      setIsComplete(turn.is_complete);
    } catch (err) {
      setInterviewError(err instanceof ApiError ? err.message : "Couldn't start the interview. Please try again.");
    } finally {
      setIsInterviewBusy(false);
    }
  }

  async function handleRespond(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !sessionId || !answer.trim()) return;
    setInterviewError(null);
    setIsInterviewBusy(true);
    const candidateMessage: InterviewMessage = {
      role: "user",
      content: answer.trim(),
      created_at: new Date().toISOString(),
    };
    setMessages((prev) => [...prev, candidateMessage]);
    setAnswer("");
    try {
      const turn = await respondToInterview(token, sessionId, candidateMessage.content);
      setMessages((prev) => [...prev, turn.message]);
      setIsComplete(turn.is_complete);
    } catch (err) {
      setInterviewError(err instanceof ApiError ? err.message : "Couldn't send your answer. Please try again.");
    } finally {
      setIsInterviewBusy(false);
    }
  }

  function resetInterview() {
    setSessionId(null);
    setMessages([]);
    setAnswer("");
    setIsComplete(false);
    setInterviewError(null);
    setInterviewRole("");
  }

  return (
    <div className="max-w-2xl space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-slate-900 mb-1">Placement Prep Engine</h1>
        <p className="text-slate-600">Mock interviews and skill roadmaps.</p>
      </div>

      {/* Skill Roadmap */}
      <div className="bg-white border border-slate-200 rounded-xl p-6">
        <h2 className="font-semibold text-slate-900 mb-3">Skill Roadmap</h2>
        <p className="text-sm text-slate-600 mb-4">
          Tell us the role you&apos;re targeting and we&apos;ll generate a
          week-by-week plan, using skills from your most recent resume
          analysis if you&apos;ve uploaded one.
        </p>

        <form onSubmit={handleGenerateRoadmap} className="flex gap-2">
          <input
            type="text"
            required
            value={targetRole}
            onChange={(e) => setTargetRole(e.target.value)}
            placeholder="e.g. Backend Developer"
            className="flex-1 rounded-lg border border-slate-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-slate-900"
          />
          <button
            type="submit"
            disabled={isGeneratingRoadmap || !targetRole.trim()}
            className="bg-slate-900 text-white rounded-lg px-4 py-2 text-sm font-medium hover:bg-slate-800 transition disabled:opacity-50 whitespace-nowrap"
          >
            {isGeneratingRoadmap ? "Generating..." : "Generate Roadmap"}
          </button>
        </form>

        {roadmapError && (
          <p className="mt-4 text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg px-3 py-2">
            {roadmapError}
          </p>
        )}

        {roadmap && (
          <div className="mt-6 space-y-5">
            <h3 className="font-semibold text-slate-900">
              Roadmap for {roadmap.target_role}
            </h3>

            {roadmap.priority_skills_to_learn.length > 0 && (
              <div>
                <h4 className="text-sm font-semibold text-slate-900 mb-1">Priority Skills to Learn</h4>
                <div className="flex flex-wrap gap-2">
                  {roadmap.priority_skills_to_learn.map((skill) => (
                    <span key={skill} className="text-xs bg-amber-50 text-amber-700 rounded-full px-3 py-1">
                      {skill}
                    </span>
                  ))}
                </div>
              </div>
            )}

            <div className="space-y-3">
              {roadmap.weeks.map((week) => (
                <div key={week.week_number} className="border border-slate-100 rounded-lg p-4">
                  <h4 className="text-sm font-semibold text-slate-900 mb-2">
                    Week {week.week_number}: {week.focus}
                  </h4>
                  <ul className="list-disc list-inside text-sm text-slate-600 space-y-1">
                    {week.tasks.map((task, i) => (
                      <li key={i}>{task}</li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Mock Interview */}
      <div className="bg-white border border-slate-200 rounded-xl p-6">
        <h2 className="font-semibold text-slate-900 mb-3">Mock Interview</h2>

        {!sessionId && (
          <>
            <p className="text-sm text-slate-600 mb-4">
              Start a short mock interview (5 questions) for a role of your choice.
            </p>
            <form onSubmit={handleStartInterview} className="flex gap-2">
              <input
                type="text"
                required
                value={interviewRole}
                onChange={(e) => setInterviewRole(e.target.value)}
                placeholder="e.g. Full-Stack Developer"
                className="flex-1 rounded-lg border border-slate-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-slate-900"
              />
              <button
                type="submit"
                disabled={isInterviewBusy || !interviewRole.trim()}
                className="bg-slate-900 text-white rounded-lg px-4 py-2 text-sm font-medium hover:bg-slate-800 transition disabled:opacity-50 whitespace-nowrap"
              >
                {isInterviewBusy ? "Starting..." : "Start Interview"}
              </button>
            </form>
          </>
        )}

        {interviewError && (
          <p className="mt-4 text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg px-3 py-2">
            {interviewError}
          </p>
        )}

        {sessionId && (
          <div>
            <div className="space-y-3 mb-4 max-h-96 overflow-y-auto">
              {messages.map((m, i) => (
                <div
                  key={i}
                  className={`rounded-lg px-3 py-2 text-sm max-w-[85%] ${
                    m.role === "model"
                      ? "bg-slate-100 text-slate-800"
                      : "bg-slate-900 text-white ml-auto"
                  }`}
                >
                  {m.content}
                </div>
              ))}
            </div>

            {!isComplete ? (
              <form onSubmit={handleRespond} className="flex gap-2">
                <input
                  type="text"
                  required
                  value={answer}
                  onChange={(e) => setAnswer(e.target.value)}
                  placeholder="Type your answer..."
                  disabled={isInterviewBusy}
                  className="flex-1 rounded-lg border border-slate-300 px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-slate-900 disabled:opacity-50"
                />
                <button
                  type="submit"
                  disabled={isInterviewBusy || !answer.trim()}
                  className="bg-slate-900 text-white rounded-lg px-4 py-2 text-sm font-medium hover:bg-slate-800 transition disabled:opacity-50"
                >
                  {isInterviewBusy ? "..." : "Send"}
                </button>
              </form>
            ) : (
              <button
                onClick={resetInterview}
                className="w-full bg-slate-100 text-slate-700 rounded-lg py-2 text-sm font-medium hover:bg-slate-200 transition"
              >
                Start a New Interview
              </button>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
