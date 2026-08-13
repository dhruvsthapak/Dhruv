import { useEffect, useState } from "react";
import StatCard from "../components/StatCard";
import { api, Overview as OverviewData } from "../lib/api";

export default function Overview() {
  const [data, setData] = useState<OverviewData | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api
      .get<OverviewData>("/api/overview")
      .then(setData)
      .catch((e) => setError(String(e)));
  }, []);

  if (error) return <ErrorBox message={error} />;
  if (!data) return <p className="text-slate-500">Loading…</p>;

  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-sm font-medium text-slate-400">
          This week's KPIs — deliberately not "applications sent"
        </h2>
        <div className="mt-3 grid grid-cols-2 gap-4 sm:grid-cols-3">
          <StatCard label="Callbacks / wk" value={data.callbacks_this_week} tone="good" />
          <StatCard label="Referral asks / wk" value={data.referral_asks_this_week} tone="good" />
          <StatCard label="Interviews / wk" value={data.interviews_this_week} tone="good" />
        </div>
      </div>

      <div>
        <h2 className="text-sm font-medium text-slate-400">Needs attention</h2>
        <div className="mt-3 grid grid-cols-2 gap-4 sm:grid-cols-3">
          <StatCard
            label="Overdue actions"
            value={data.overdue_actions}
            tone={data.overdue_actions > 0 ? "warn" : "default"}
            hint="Thank-yous, follow-ups, referral asks past cadence"
          />
          <StatCard
            label="Silent threads"
            value={data.silent_flags}
            tone={data.silent_flags > 0 ? "warn" : "default"}
            hint="No activity in 14+ days"
          />
          <StatCard label="Queue depth" value={data.queue_depth} hint="New jobs awaiting triage" />
        </div>
      </div>

      <div>
        <h2 className="text-sm font-medium text-slate-400">Pipeline size</h2>
        <div className="mt-3 grid grid-cols-2 gap-4 sm:grid-cols-3">
          <StatCard label="Active applications" value={data.active_applications} />
          <StatCard label="Active referrals" value={data.active_referrals} />
        </div>
      </div>
    </div>
  );
}

export function ErrorBox({ message }: { message: string }) {
  return (
    <div className="rounded-lg border border-red-900 bg-red-950/40 p-4 text-sm text-red-300">
      <p className="font-medium">Couldn't reach the backend.</p>
      <p className="mt-1 text-red-400">{message}</p>
      <p className="mt-2 text-red-500">
        Is the backend running? <code>make dev</code> should start it on :8000.
      </p>
    </div>
  );
}
