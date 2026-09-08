import Link from "next/link";

export default function DashboardHome() {
  return (
    <div>
      <h1 className="text-2xl font-bold text-slate-900 mb-1">Welcome back</h1>
      <p className="text-slate-600 mb-8">What would you like to work on today?</p>

      <div className="grid sm:grid-cols-2 gap-6">
        <Link
          href="/dashboard/resume"
          className="group bg-white border border-slate-200 rounded-xl p-6 hover:border-slate-900 hover:shadow-md transition"
        >
          <div className="text-3xl mb-3">📄</div>
          <h2 className="font-semibold text-slate-900 mb-1">AI Resume Analyzer</h2>
          <p className="text-sm text-slate-600">
            Upload your resume for an instant ATS score, section-by-section
            improvement tips, and job role suggestions.
          </p>
        </Link>

        <Link
          href="/dashboard/placement-prep"
          className="group bg-white border border-slate-200 rounded-xl p-6 hover:border-slate-900 hover:shadow-md transition"
        >
          <div className="text-3xl mb-3">🗣️</div>
          <h2 className="font-semibold text-slate-900 mb-1">Placement Prep Engine</h2>
          <p className="text-sm text-slate-600">
            Mock interviews and personalized skill roadmaps.
          </p>
        </Link>
      </div>
    </div>
  );
}
