"use client";

import { useState } from "react";
import { useAuth } from "@/lib/auth-context";
import { analyzeResume, ResumeAnalysis, ApiError } from "@/lib/api";

export default function ResumeAnalyzerPage() {
  const { token } = useAuth();
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<ResumeAnalysis | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  async function handleAnalyze() {
    if (!file || !token) return;
    setError(null);
    setResult(null);
    setIsAnalyzing(true);
    try {
      const analysis = await analyzeResume(token, file);
      setResult(analysis);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Analysis failed. Please try again.");
    } finally {
      setIsAnalyzing(false);
    }
  }

  return (
    <div className="max-w-2xl">
      <h1 className="text-2xl font-bold text-slate-900 mb-1">AI Resume Analyzer</h1>
      <p className="text-slate-600 mb-6">
        Upload a PDF resume to get an ATS score, feedback, and role suggestions.
      </p>

      <div className="bg-white border border-slate-200 rounded-xl p-6 mb-6">
        <label
          htmlFor="resume-file"
          className="flex flex-col items-center justify-center border-2 border-dashed border-slate-300 rounded-lg py-10 cursor-pointer hover:border-slate-900 transition"
        >
          <span className="text-slate-600 text-sm">
            {file ? file.name : "Click to select a PDF resume"}
          </span>
          <input
            id="resume-file"
            type="file"
            accept="application/pdf"
            className="hidden"
            onChange={(e) => setFile(e.target.files?.[0] ?? null)}
          />
        </label>

        <button
          onClick={handleAnalyze}
          disabled={!file || isAnalyzing}
          className="mt-4 w-full bg-slate-900 text-white rounded-lg py-2.5 text-sm font-medium hover:bg-slate-800 transition disabled:opacity-50"
        >
          {isAnalyzing ? "Analyzing..." : "Analyze Resume"}
        </button>

        {error && (
          <p className="mt-4 text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg px-3 py-2">
            {error}
          </p>
        )}
      </div>

      {result && (
        <div className="bg-white border border-slate-200 rounded-xl p-6 space-y-4">
          <div className="flex items-center gap-4">
            <div className="text-4xl font-bold text-slate-900">
              {result.ats_score !== null ? Math.round(result.ats_score) : "—"}
            </div>
            <div className="text-sm text-slate-500">ATS Score / 100</div>
          </div>

          {result.feedback && (
            <div>
              <h3 className="text-sm font-semibold text-slate-900 mb-1">Feedback</h3>
              <p className="text-sm text-slate-600">{result.feedback}</p>
            </div>
          )}

          {result.identified_skills && (
            <div>
              <h3 className="text-sm font-semibold text-slate-900 mb-1">Identified Skills</h3>
              <div className="flex flex-wrap gap-2">
                {result.identified_skills.split(",").map((skill) => (
                  <span
                    key={skill}
                    className="text-xs bg-slate-100 text-slate-700 rounded-full px-3 py-1"
                  >
                    {skill.trim()}
                  </span>
                ))}
              </div>
            </div>
          )}

          {result.suggested_roles && (
            <div>
              <h3 className="text-sm font-semibold text-slate-900 mb-1">Suggested Roles</h3>
              <div className="flex flex-wrap gap-2">
                {result.suggested_roles.split(",").map((role) => (
                  <span
                    key={role}
                    className="text-xs bg-blue-50 text-blue-700 rounded-full px-3 py-1"
                  >
                    {role.trim()}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
