"use client";

import { useEffect, useState, ReactNode } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { useAuth } from "@/lib/auth-context";
import { getAnalytics, Analytics, ApiError } from "@/lib/api";

export default function DashboardLayout({ children }: { children: ReactNode }) {
  const { token, isLoading, logout } = useAuth();
  const router = useRouter();
  const [analytics, setAnalytics] = useState<Analytics | null>(null);
  const [analyticsError, setAnalyticsError] = useState<string | null>(null);

  useEffect(() => {
    if (!isLoading && !token) {
      router.push("/");
    }
  }, [isLoading, token, router]);

  useEffect(() => {
    if (!token) return;
    getAnalytics(token)
      .then(setAnalytics)
      .catch((err) => {
        setAnalyticsError(err instanceof ApiError ? err.message : "Couldn't load analytics");
      });
  }, [token]);

  if (isLoading || !token) {
    return (
      <main className="flex-1 flex items-center justify-center">
        <p className="text-slate-500">Loading...</p>
      </main>
    );
  }

  return (
    <div className="flex-1 flex flex-col bg-slate-50">
      <header className="bg-white border-b border-slate-200">
        <div className="max-w-5xl mx-auto px-4 py-4 flex items-center justify-between">
          <Link href="/dashboard" className="font-semibold text-slate-900">
            AI Resume Analyzer
          </Link>

          <div className="flex items-center gap-4">
            {analyticsError && (
              <span className="text-xs text-red-500">{analyticsError}</span>
            )}
            {analytics && (
              <div className="hidden sm:flex items-center gap-4 text-sm bg-slate-50 border border-slate-200 rounded-lg px-4 py-2">
                <div className="text-center">
                  <div className="font-semibold text-slate-900">
                    {analytics.latest_resume_score !== null
                      ? Math.round(analytics.latest_resume_score)
                      : "—"}
                  </div>
                  <div className="text-slate-500 text-xs">Resume Score</div>
                </div>
                <div className="w-px h-8 bg-slate-200" />
                <div className="text-center">
                  <div className="font-semibold text-slate-900">
                    {analytics.total_interviews_taken}
                  </div>
                  <div className="text-slate-500 text-xs">Mock Interviews</div>
                </div>
                <div className="w-px h-8 bg-slate-200" />
                <div className="text-center">
                  <div className="font-semibold text-slate-900">
                    {analytics.total_identified_skills}
                  </div>
                  <div className="text-slate-500 text-xs">Skills Found</div>
                </div>
              </div>
            )}
            <button
              onClick={() => {
                logout();
                router.push("/");
              }}
              className="text-sm text-slate-500 hover:text-slate-900"
            >
              Log out
            </button>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-5xl w-full mx-auto px-4 py-8">{children}</main>
    </div>
  );
}
