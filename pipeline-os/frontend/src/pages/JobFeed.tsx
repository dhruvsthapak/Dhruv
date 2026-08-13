import { useEffect, useState } from "react";
import { api, Job } from "../lib/api";
import { ErrorBox } from "./Overview";

export default function JobFeed() {
  const [jobs, setJobs] = useState<Job[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [syncing, setSyncing] = useState(false);
  const [syncResult, setSyncResult] = useState<string | null>(null);

  const load = () => {
    api
      .get<Job[]>("/api/jobs")
      .then(setJobs)
      .catch((e) => setError(String(e)));
  };

  useEffect(load, []);

  const runSync = async () => {
    setSyncing(true);
    setSyncResult(null);
    try {
      const result = await api.post<Record<string, number>>("/api/jobs/sync");
      setSyncResult(
        `Checked ${result.companies_checked} referral companies · ${result.jobs_created} new · ${result.jobs_updated} updated`,
      );
      load();
    } catch (e) {
      setSyncResult(`Sync failed: ${e}`);
    } finally {
      setSyncing(false);
    }
  };

  if (error) return <ErrorBox message={error} />;

  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <div>
          <h2 className="text-lg font-semibold">Job Feed</h2>
          <p className="text-sm text-slate-500">
            Greenhouse / Lever / Ashby sweep of companies flagged as referral targets. WARM roles
            (referral path exists) rank above COLD.
          </p>
        </div>
        <button
          onClick={runSync}
          disabled={syncing}
          className="rounded-md bg-emerald-600 px-3 py-1.5 text-sm font-medium text-white hover:bg-emerald-500 disabled:opacity-50"
        >
          {syncing ? "Syncing…" : "Sync now"}
        </button>
      </div>
      {syncResult && <p className="mb-4 text-xs text-slate-400">{syncResult}</p>}

      {jobs === null ? (
        <p className="text-slate-500">Loading…</p>
      ) : jobs.length === 0 ? (
        <EmptyState />
      ) : (
        <div className="space-y-2">
          {jobs.map((job) => (
            <JobRow key={job.id} job={job} />
          ))}
        </div>
      )}
    </div>
  );
}

function JobRow({ job }: { job: Job }) {
  return (
    <div className="rounded-lg border border-slate-800 bg-slate-900/50 p-4">
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            {job.warm_path && (
              <span className="rounded bg-emerald-900 px-1.5 py-0.5 text-[10px] font-semibold uppercase text-emerald-300">
                Warm
              </span>
            )}
            <a href={job.url} target="_blank" rel="noreferrer" className="font-medium hover:underline">
              {job.title}
            </a>
          </div>
          <p className="text-sm text-slate-400">
            {job.company_name}
            {job.location ? ` · ${job.location}` : ""}
          </p>
          {job.analyst_note && <p className="mt-1 text-xs text-slate-500">{job.analyst_note}</p>}
        </div>
        <div className="text-right">
          <div className="text-lg font-semibold">{job.score ?? "—"}</div>
          <div className="text-[10px] uppercase text-slate-500">fit score</div>
        </div>
      </div>
    </div>
  );
}

function EmptyState() {
  return (
    <div className="rounded-lg border border-dashed border-slate-800 p-8 text-center text-sm text-slate-500">
      No jobs yet. Add referral companies with a Greenhouse/Lever/Ashby board (Referral Tracker →
      add company) then hit "Sync now". LinkedIn/Naukri/Indeed capture is a Phase 2 extension
      feature — not built yet.
    </div>
  );
}
