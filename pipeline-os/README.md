# Pipeline OS — Phase 1

Single-user, localhost job search operating system. Full spec in the original
handover kit (`KICKOFF_PROMPT.txt` / the HANDOVER document it references);
this is Phase 1 only, per that kickoff: referral CRM, application tracker
with a follow-up cadence engine, Greenhouse/Lever/Ashby connectors, and a
four-page dashboard. No resume/cover-letter/message generation yet — that's
Phase 2.

## Run it

```bash
cd pipeline-os
make setup   # one-time: venv, deps, .env with a generated token, seeds the DB
make dev     # backend on :8000, frontend on :5173
```

Open http://localhost:5173.

## What's here

- `backend/` — FastAPI + SQLAlchemy (SQLite, WAL) + APScheduler
- `frontend/` — Vite + React + TS + Tailwind
- `scripts/seed.py` — loads Section 0 ground truth + the four live
  application processes into the DB
- `backend/tests/` — cadence engine, matching engine, connector parsing

## What's stubbed for Phase 2+

- Chrome extension (capture, assist-fill, pause-gate)
- Resume/cover letter/message generation + guardrail validator
- Real embeddings (sentence-transformers) and LLM-based JD classification —
  Phase 1's matching engine uses keyword-overlap heuristics instead
  (`backend/app/services/matching.py` documents each stub)
- Company research module, interview prep packets
- IMAP email-alert parsing, Playwright career-page fetches
- Analytics/learning loop (weight tuning from outcomes)

See the code comments in `matching.py` and `cadence.py` for exactly which
sub-scores are real vs. placeholder.
