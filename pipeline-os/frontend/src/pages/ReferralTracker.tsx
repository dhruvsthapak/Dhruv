import { useEffect, useState } from "react";
import { api, Company, Contact, Referral } from "../lib/api";
import { ErrorBox } from "./Overview";

const STAGES = ["identified", "asked", "intro_made", "applied_with_referral", "response"];

export default function ReferralTracker() {
  const [referrals, setReferrals] = useState<Referral[] | null>(null);
  const [contacts, setContacts] = useState<Contact[]>([]);
  const [companies, setCompanies] = useState<Company[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([
      api.get<Referral[]>("/api/referrals"),
      api.get<Contact[]>("/api/contacts"),
      api.get<Company[]>("/api/companies"),
    ])
      .then(([r, c, co]) => {
        setReferrals(r);
        setContacts(c);
        setCompanies(co);
      })
      .catch((e) => setError(String(e)));
  }, []);

  if (error) return <ErrorBox message={error} />;

  const contactName = (id: number) => contacts.find((c) => c.id === id)?.name ?? `#${id}`;
  const companyName = (id: number | null) =>
    id ? companies.find((c) => c.id === id)?.name ?? `#${id}` : "—";

  return (
    <div>
      <h2 className="mb-1 text-lg font-semibold">Referral Tracker</h2>
      <p className="mb-4 text-sm text-slate-500">
        Priority 1 module (channel diagnosis: cold applying without referrals is the bottleneck).
        Follow-up cadence on an ask: 3 days.
      </p>

      {referrals === null ? (
        <p className="text-slate-500">Loading…</p>
      ) : referrals.length === 0 ? (
        <div className="rounded-lg border border-dashed border-slate-800 p-8 text-center text-sm text-slate-500">
          No referrals logged yet. Import your referral company list and contacts via the API
          (CSV import UI is a Phase 2 item) and log asks here as you make them.
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-3 md:grid-cols-5">
          {STAGES.map((stage) => (
            <div key={stage} className="rounded-lg border border-slate-800 bg-slate-900/30 p-2">
              <h3 className="mb-2 px-1 text-xs font-semibold uppercase tracking-wide text-slate-500">
                {stage.replace(/_/g, " ")}
              </h3>
              <div className="space-y-2">
                {referrals
                  .filter((r) => r.status === stage)
                  .map((r) => (
                    <div
                      key={r.id}
                      className={`rounded-md border p-2 text-xs ${
                        r.overdue ? "border-amber-700 bg-amber-950/30" : "border-slate-800 bg-slate-900/60"
                      }`}
                    >
                      <div className="font-medium text-slate-200">{contactName(r.contact_id)}</div>
                      <div className="text-slate-500">{companyName(r.company_id)}</div>
                      {r.overdue && <div className="mt-1 text-amber-400">follow-up overdue</div>}
                    </div>
                  ))}
              </div>
            </div>
          ))}
        </div>
      )}

      <div className="mt-8">
        <h3 className="mb-2 text-sm font-medium text-slate-400">Companies on file</h3>
        <div className="grid grid-cols-1 gap-2 sm:grid-cols-2">
          {companies.map((c) => (
            <div key={c.id} className="rounded-md border border-slate-800 bg-slate-900/40 p-3 text-sm">
              <div className="flex items-center gap-2">
                <span className="font-medium">{c.name}</span>
                {c.referral_flag && (
                  <span className="rounded bg-emerald-900 px-1.5 py-0.5 text-[10px] uppercase text-emerald-300">
                    referral target
                  </span>
                )}
              </div>
              {c.notes && <p className="mt-1 text-xs text-slate-500">{c.notes}</p>}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
