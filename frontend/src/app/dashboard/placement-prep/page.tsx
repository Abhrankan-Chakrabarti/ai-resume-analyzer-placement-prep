"use client";

import { useState } from "react";
import { useAuth } from "@/lib/auth-context";
import { generateRoadmap, Roadmap, ApiError } from "@/lib/api";

export default function PlacementPrepPage() {
  const { token } = useAuth();
  const [targetRole, setTargetRole] = useState("");
  const [roadmap, setRoadmap] = useState<Roadmap | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isGenerating, setIsGenerating] = useState(false);

  async function handleGenerate(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !targetRole.trim()) return;
    setError(null);
    setRoadmap(null);
    setIsGenerating(true);
    try {
      const result = await generateRoadmap(token, targetRole.trim());
      setRoadmap(result);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Roadmap generation failed. Please try again.");
    } finally {
      setIsGenerating(false);
    }
  }

  return (
    <div className="max-w-2xl">
      <h1 className="text-2xl font-bold text-slate-900 mb-1">Placement Prep Engine</h1>
      <p className="text-slate-600 mb-6">Mock interviews and skill roadmaps.</p>

      <div className="bg-white border border-slate-200 rounded-xl p-6 mb-6">
        <h2 className="font-semibold text-slate-900 mb-3">Skill Roadmap</h2>
        <p className="text-sm text-slate-600 mb-4">
          Tell us the role you&apos;re targeting and we&apos;ll generate a
          week-by-week plan, using skills from your most recent resume
          analysis if you&apos;ve uploaded one.
        </p>

        <form onSubmit={handleGenerate} className="flex gap-2">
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
            disabled={isGenerating || !targetRole.trim()}
            className="bg-slate-900 text-white rounded-lg px-4 py-2 text-sm font-medium hover:bg-slate-800 transition disabled:opacity-50 whitespace-nowrap"
          >
            {isGenerating ? "Generating..." : "Generate Roadmap"}
          </button>
        </form>

        {error && (
          <p className="mt-4 text-sm text-red-600 bg-red-50 border border-red-200 rounded-lg px-3 py-2">
            {error}
          </p>
        )}
      </div>

      {roadmap && (
        <div className="bg-white border border-slate-200 rounded-xl p-6 mb-6 space-y-5">
          <div>
            <h3 className="font-semibold text-slate-900 mb-1">
              Roadmap for {roadmap.target_role}
            </h3>
          </div>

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

      <div className="bg-white border border-slate-200 rounded-xl p-8 text-center">
        <div className="text-3xl mb-3">🚧</div>
        <h2 className="font-semibold text-slate-900 mb-1">Mock Interviews -- Coming soon</h2>
        <p className="text-sm text-slate-600">
          Interactive mock interviews aren&apos;t built yet -- this needs
          multi-turn conversational state that&apos;s a bigger, separate
          effort from the roadmap generator above.
        </p>
      </div>
    </div>
  );
}
