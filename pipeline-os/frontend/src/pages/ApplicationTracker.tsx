import { useEffect, useState } from "react";
import { api, Application } from "../lib/api";
import { ErrorBox } from "./Overview";

const EVENT_TYPES = [
  "applied",
  "viewed",
  "interview_round",
  "thank_you_sent",
  "referral_ask_sent",
  "followup_sent",
  "response",
  "ctc_discussion",
  "rejected",
  "offer",
];

function fmtDate(iso: string | null) {
  if (!iso) return "—";
  return new Date(iso).toLocaleDateString(undefined, { month: "short", day: "numeric" });
}

export default function ApplicationTracker() {
  const [apps, setApps] = useState<Application[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [expanded, setExpanded] = useState<number | null>(null);

  const load = () => {
    api
      .get<Application[]>("/api/applications")
      .then(setApps)
      .catch((e) => setError(String(e)));
  };

  useEffect(load, []);

  const logEvent = async (appId: number, eventType: string) => {
    await api.post(`/api/applications/${appId}/events`, { event_type: eventType });
    load();
  };

  if (error) return <ErrorBox message={error} />;
  if (apps === null) return <p className="text-slate-500">Loading…</p>;

  return (
    <div>
      <h2 className="mb-1 text-lg font-semibold">Application Tracker</h2>
      <p className="mb-4 text-sm text-slate-500">
        Overdue actions sort to the top. Cadence: interview→thank-you +1d, referral ask→+3d, cold
        apply→+5d, follow-up→+7d, silent flag past 14 days of no activity.
      </p>
      <div className="space-y-3">
        {apps.map((a) => (
          <div
            key={a.id}
            className={`rounded-lg border p-4 ${
              a.overdue ? "border-amber-700 bg-amber-950/20" : "border-slate-800 bg-slate-900/50"
            }`}
          >
            <div className="flex items-start justify-between gap-4">
              <div>
                <div className="flex items-center gap-2">
                  <span className="font-medium">{a.role_title}</span>
                  <span className="text-xs text-slate-500">@ {a.company_name}</span>
                  <span className="rounded bg-slate-800 px-1.5 py-0.5 text-[10px] uppercase text-slate-400">
                    {a.status}
                  </span>
                </div>
                {a.next_action && (
                  <p className={`mt-1 text-sm ${a.overdue ? "text-amber-400" : "text-slate-400"}`}>
                    {a.overdue ? "Overdue: " : "Next: "}
                    {a.next_action}
                    {a.next_action_due && ` (due ${fmtDate(a.next_action_due)})`}
                  </p>
                )}
                {a.notes && <p className="mt-1 text-xs text-slate-500">{a.notes}</p>}
              </div>
              <button
                className="text-xs text-slate-400 underline"
                onClick={() => setExpanded(expanded === a.id ? null : a.id)}
              >
                {expanded === a.id ? "hide" : `${a.events.length} events`}
              </button>
            </div>

            {expanded === a.id && (
              <div className="mt-3 border-t border-slate-800 pt-3">
                <ul className="space-y-1 text-xs text-slate-400">
                  {a.events.map((e) => (
                    <li key={e.id}>
                      {fmtDate(e.event_at)} — {e.event_type.replace(/_/g, " ")}
                      {e.note ? ` (${e.note})` : ""}
                    </li>
                  ))}
                </ul>
                <div className="mt-3 flex flex-wrap gap-1.5">
                  {EVENT_TYPES.map((et) => (
                    <button
                      key={et}
                      onClick={() => logEvent(a.id, et)}
                      className="rounded border border-slate-700 px-2 py-1 text-[11px] text-slate-300 hover:bg-slate-800"
                    >
                      + {et.replace(/_/g, " ")}
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
