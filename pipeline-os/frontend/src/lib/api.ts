const TOKEN = import.meta.env.VITE_API_TOKEN || "dev-token-change-me";

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const res = await fetch(path, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${TOKEN}`,
      ...options.headers,
    },
  });
  if (!res.ok) {
    const body = await res.text();
    throw new Error(`${res.status} ${res.statusText}: ${body}`);
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

export const api = {
  get: <T>(path: string) => request<T>(path),
  post: <T>(path: string, data?: unknown) =>
    request<T>(path, { method: "POST", body: data ? JSON.stringify(data) : undefined }),
  patch: <T>(path: string, data?: unknown) =>
    request<T>(path, { method: "PATCH", body: data ? JSON.stringify(data) : undefined }),
};

export interface Overview {
  callbacks_this_week: number;
  referral_asks_this_week: number;
  interviews_this_week: number;
  overdue_actions: number;
  queue_depth: number;
  active_applications: number;
  active_referrals: number;
  silent_flags: number;
}

export interface Job {
  id: number;
  source: string;
  source_id: string;
  url: string;
  title: string;
  company_name: string;
  location: string | null;
  remote_flag: boolean;
  salary_min: number | null;
  salary_max: number | null;
  currency: string | null;
  posted_at: string | null;
  status: string;
  score: number | null;
  score_breakdown: Record<string, unknown> | null;
  warm_path: boolean;
  analyst_note: string | null;
  apply_url: string | null;
}

export interface ApplicationEvent {
  id: number;
  application_id: number;
  event_type: string;
  event_at: string;
  note: string | null;
}

export interface Application {
  id: number;
  job_id: number | null;
  company_name: string;
  role_title: string;
  channel: string;
  status: string;
  applied_at: string;
  notes: string | null;
  events: ApplicationEvent[];
  next_action: string | null;
  next_action_due: string | null;
  overdue: boolean;
  days_since_last_event: number | null;
}

export interface Contact {
  id: number;
  company_id: number | null;
  name: string;
  role: string | null;
  relationship_type: string | null;
  strength: number;
}

export interface Company {
  id: number;
  name: string;
  referral_flag: boolean;
  careers_api_type: string;
  careers_url: string | null;
  board_token: string | null;
  industry: string | null;
  notes: string | null;
}

export interface Referral {
  id: number;
  contact_id: number;
  company_id: number | null;
  job_id: number | null;
  status: string;
  ask_type: string | null;
  asked_at: string | null;
  response_at: string | null;
  notes: string | null;
  overdue: boolean;
}
