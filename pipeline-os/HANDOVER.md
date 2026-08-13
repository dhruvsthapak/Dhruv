# PROJECT HANDOVER DOCUMENT
## AI-Powered Job Search & Application Platform ("Pipeline OS")
### Prepared for transfer to ChatGPT for continued development

**Candidate/Owner:** Dhruv Sthapak, Pune, India — sthapakdhruv@gmail.com — linkedin.com/in/dhruvsthapak
**Document status:** Production handover. Treat every item in Section 0 as immutable ground truth. Everything else is engineering design open to iteration.
**Prepared:** July 2026

---

# SECTION 0 — GROUND TRUTH AND NON-NEGOTIABLE CONSTRAINTS

Read this section before any other. The receiving AI must not regenerate, "improve," or infer around any item marked LOCKED. These are verified facts and integrity boundaries established across months of prior work. Violating them creates verification risk in live hiring processes.

## 0.1 Canonical career timeline (LOCKED)

| Role | Company | Dates |
|---|---|---|
| Key Account Manager (Marketing) | PHN Technology Pvt Ltd | Jan 2025 – May 2026 |
| Senior Marketing Communication Executive | Knowledge Units | May 2024 – Oct 2024 |
| Social Media Manager | Pixelfox | Nov 2022 – May 2024 |
| Social Media Strategist | Brand Aura | Nov 2021 – Oct 2022 |
| Social Media & Client Relations Manager | Impetus Advertising | Jan 2019 – Mar 2021 |

The May 2024 transition date (Pixelfox → Knowledge Units) is the resolved canonical version. A deprecated resume version showing Jan 2024 exists; it must never be used as a data source. Any resume the system parses showing Jan 2024 for these roles is stale input.

Education: BBA, DAVV Indore, 2021–2024 (completed alongside full-time work). B.Tech, MIT ADT University Pune, 2017–2021. No MBA.

Known gap a recruiter will ask about: Mar 2021 – Nov 2021 (~7 months). Explanation on record: B.Tech completion / BBA start transition. The system's interview-prep module should surface this as a prepared answer, not hide it.

## 0.2 Verified results ledger (LOCKED — the only metrics the system may use)

- Barukas (US D2C): CPA $40 → $13, 68% reduction, Meta Ads.
- Learnovate Healthcare (UAE): CPL AED 92 → AED 9.62, 90% reduction; 460% lead growth at 16% lower spend.
- ITESKUL: 51 Google Ads campaigns from zero across 5 languages; 5,599 qualified leads; ~INR 2.06 Cr estimated revenue; best CPL INR 48.
- ITC Bingo Mad Angles AI Meme Gallery: 50.7M reach, 51.9M impressions, 5.6M engagements, 5,346 entries, 31.6M views, INR 17L earned PR.
- Westin Pune: 5.5M FB reach (+88% YoY), 8.6M IG reach (+317%), 255% profile visit growth.
- Knowledge Units cross-account: 30% CPA cut in 6 months; conversion rate tripled across 8 A/B tests; 90-day retention +15%.
- PHN Technology: portfolio +45% YoY, multi-year renewal +80%, closed a 40% adoption gap, Director Summit with 50+ decision makers.

CAUTION FLAGS on PHN figures (45% / 80% / 40%): baselines are not on file. These numbers may appear in bullets but must never be promoted to hero metrics, bolded, or used as headline claims in generated materials until the owner supplies baseline data. This is an existing, deliberate decision.

Awards (LOCKED attribution): DIGIES Gold + two Silvers (ITC Bingo). Trendies Gold and Digixx Silver (ITC Bingo). Afaqs Foxglove Gold for the **Phoenix Citadel Mall launch** — NOT Westin Pune. A prior document misattributed this; the correction is final. PHN Award of Excellence.

## 0.3 Fabrication boundary (LOCKED — hard constraints on all generation modules)

1. **No invented direct reports.** The owner has no confirmed people-management record. The system must never generate "led a team of N," "managed direct reports," or team-leadership keywords into resumes or messages. If a JD requires people management, the matching engine flags it as a disqualifier or stretch — it does not paper over it.
2. **No unearned tool claims.** No HubSpot, Salesforce, Braze, Marketo, SQL, or any platform not in the verified skills list. Verified stack: Meta Ads, Google Ads (Search/Display/PMax), GA4, GTM, Looker Studio, Tableau, Asana, JIRA, Hootsuite, Sprout Social, WordPress, Click-to-WhatsApp, email marketing.
3. **No title changes.** Real titles only. A prior draft relabeling the Pixelfox role as "Social Media Project Manager" was rejected and stays rejected.
4. **No phantom engagements.** No invented freelance/consulting work to cover the 2021 gap.
5. **IIT framing.** PHN runs programs in IIT/NIT/IIIT Centre of Excellence labs. It is not IIT-accredited. Generated copy must say "COE labs," never imply accreditation.
6. **Reframing is permitted; invention is not.** Recasting real work in a target role's vocabulary is fair game. Adding facts is not.

These rules must be encoded as a validation layer that runs on every generated resume, cover letter, and message before it reaches the review queue (see 4.9, Guardrail Agent).

## 0.4 Strategic diagnosis the system must be built around (LOCKED)

100+ cold applications produced near-zero callbacks. The verified diagnosis: **channel failure, not CV failure.** Cold applying without referrals is the bottleneck. Therefore the platform's priority ordering is inverted from a typical auto-apply tool:

- **Priority 1:** Referral CRM and warm-path discovery (Section 8).
- **Priority 2:** Application analytics — learning which channel/variant/role-type converts (Sections 4, 12).
- **Priority 3:** Triage and drafting assistance.
- **Deliberately deprioritized:** raw application volume. Automating the failing channel scales rejection.

Any future contributor proposing "apply to 50 jobs a day automatically" is optimizing the wrong metric. The KPI is callbacks per week and referral conversations per week, not applications submitted.

## 0.5 Open inputs the system needs from the owner

- Canonical salary floor. Historical figures on file conflict (Indeed profile floor vs a 12 LPA dossier figure vs session-level targets). The matching engine's salary weight cannot be calibrated until one number is confirmed. Default assumption until then: 12 LPA floor, 14–18 LPA target band for Manager roles.
- Direct-report history: owner has acknowledged managing a team at some point but has not named the company or headcount. If confirmed, boundary 0.3(1) relaxes for that specific claim only.
- International work eligibility / visa status: unconfirmed.

## 0.6 Owner working preferences (apply to all generated text)

Terse, direct, no filler, no motivational tone, no em-dash-free constraint violations — the owner explicitly bans dashes in casual copy, prefers natural sharp register. Facts, inferences, and guesses must be tagged and confidence-scored. Gaps flagged before execution, briefly, without blocking. Preferred deliverable format for role evaluation: scored shortlist with apply links, fit scores, honest verdicts.

---

# 1. EXECUTIVE SUMMARY

## Vision
A locally hosted, single-user job search operating system that treats the owner's search like a managed sales pipeline: sourcing (job discovery), qualification (matching and scoring), warm-path routing (referral CRM), personalized outreach (human-approved drafts), and closed-loop learning (response analytics feeding back into scoring). The human approves every outbound action. The AI does the reading, scoring, drafting, and remembering.

## Workflow in one paragraph
The dashboard boots locally. Connectors pull new postings from configured job sources on a schedule. Each posting is parsed, embedded, and scored against the master resume and the constraint set (Section 0). High-scoring roles enter a triage queue. For each queued role, the system checks the referral company list and LinkedIn-network notes for a warm path; warm-path roles are prioritized over cold ones regardless of raw fit score. The owner reviews the queue, approves roles, and the system generates a tailored resume variant, cover letter, and outreach message — each passed through the guardrail validator — for the owner to send manually or via one-click assisted actions. Every outcome (view, reply, rejection, interview) is logged. Weekly analytics recompute which channels, variants, and role archetypes convert, and the scoring weights adjust.

## Expected outputs
Daily: a triaged, scored job feed with warm/cold routing. Per application: a validated CV variant (LaTeX-sourced PDF), cover letter, recruiter message, and tracker entry. Weekly: a conversion report (callbacks per channel, per CV variant, per role type). Ongoing: a recruiter CRM, referral status board, interview prep packets built from the verified results ledger.

## Scalability
Single-user local-first now. The architecture separates connectors, scoring, generation, and UI behind a REST API so any layer can later move to cloud (Supabase for DB, hosted LLM orchestration) or multi-user without rewriting the core. New job sources are added as connector plugins conforming to one interface (Section 7).

---

# 2. SYSTEM ARCHITECTURE

## 2.1 Component map

```
┌─────────────────────────────────────────────────────────────┐
│  Chrome Extension (MV3)                                      │
│  capture, extract, assist-fill, sync ──────────────┐        │
└────────────────────────────────────────────────────┼────────┘
                                                     │ localhost REST + WebSocket
┌────────────────────────────────────────────────────▼────────┐
│  Backend: FastAPI (Python 3.12)                              │
│  ├── Connector Manager (job source plugins, scheduler)       │
│  ├── Parser Service (JD + resume parsing, spaCy + LLM)      │
│  ├── Embedding Service (local, sentence-transformers)        │
│  ├── Matching Engine (weighted scoring, Section 10)          │
│  ├── Generation Service (LLM orchestration, Section 4/11)    │
│  ├── Guardrail Validator (Section 0.3 enforcement)           │
│  ├── Referral Engine (Section 8)                             │
│  ├── Analytics Engine (conversion attribution)               │
│  └── Notification Service (desktop + optional email digest)  │
├──────────────────────────────────────────────────────────────┤
│  Storage                                                      │
│  ├── SQLite (WAL mode) — all structured data                 │
│  ├── ChromaDB — embeddings (jobs, resume chunks, messages)   │
│  └── /data filesystem — resumes (LaTeX source, PDF), JDs,    │
│      screenshots, exports, logs                              │
├──────────────────────────────────────────────────────────────┤
│  Frontend: React + Vite, Tailwind, served at localhost:5173  │
│  Backend at localhost:8000                                    │
└──────────────────────────────────────────────────────────────┘
External: Anthropic/OpenAI API (generation), sentence-transformers
(local embeddings), Playwright (owner-triggered fetch of JS-rendered
career pages), job source APIs/RSS where legally available.
```

## 2.2 Component responsibilities

**Frontend.** React SPA. Pages per Section 12. Talks only to the FastAPI backend. No direct external calls. WebSocket channel for live sync from the extension and long-running generation jobs.

**Backend.** FastAPI monolith with internal service modules (not microservices — single user, no need). APScheduler for connector runs. All LLM calls routed through one orchestration module with logging, cost tracking, retries, and model fallback.

**Database.** SQLite in WAL mode. Core tables: `jobs`, `companies`, `applications`, `contacts` (recruiter CRM), `referrals`, `messages`, `resume_versions`, `interviews`, `events` (append-only activity log for analytics), `scores`, `settings`, `prompt_library`. Full schema in Section 14. PostgreSQL migration path preserved by using SQLAlchemy and avoiding SQLite-only features.

**Local AI components.** Embeddings via `sentence-transformers` (all-MiniLM-L6-v2 baseline, upgrade to bge-large if recall is weak). Keyword/skill extraction via spaCy + curated marketing-skill taxonomy (seeded from the verified skills list in 0.3). Deterministic ATS checks (formatting lint, keyword coverage) run locally — no LLM cost.

**Cloud AI components.** Resume tailoring, cover letters, recruiter messages, JD interpretation, company research summaries, interview prep. Claude (claude-sonnet-4-6 class) recommended as primary for long-context resume work; any equivalent model works. All prompts live in a versioned prompt library table so the owner can edit without code changes.

**Browser automation.** Playwright, owner-triggered only, for fetching JS-rendered pages (Amazon careers, some ATS-hosted JDs) that return empty shells to plain fetch. Never used for unattended crawling of authenticated sites. RISK NOTE: unattended scraping of LinkedIn/Naukri violates their ToS and triggers account restriction; the design confines automation to (a) public unauthenticated pages, (b) pages the owner has open in their own browser via the extension, which reads the DOM the user is already viewing — a materially lower-risk pattern than headless crawling.

**Authentication.** Localhost-only binding (127.0.0.1). Single bearer token generated at first run, stored in OS keychain, required on every API call (defends against other local processes and drive-by CSRF from malicious web pages hitting localhost). Extension stores the token in `chrome.storage.local`.

**Logging.** Structured JSON logs (loguru). Every LLM call logged with prompt hash, model, tokens, cost. Every outbound artifact (sent message, submitted application) logged immutably in `events`.

**Analytics.** SQL over `events`: funnel per channel, per CV variant, per role archetype; time-to-response distributions; weekly cohort of applications. Rendered in the dashboard, exportable CSV.

**Notifications.** Local desktop notifications (via the dashboard when open); optional daily email digest through the owner's own SMTP credentials. No third-party notification service.

---

# 3. COMPLETE WORKFLOW

Stage-by-stage, from boot to offer.

**1. Boot.** `make dev` starts backend + frontend. Backend health check verifies DB, ChromaDB, LLM key, connector configs. Dashboard opens to Overview.

**2. Sync jobs.** Scheduler (or manual "Sync now") runs enabled connectors. Each connector returns normalized `JobPosting` objects (schema in 7.1). Deduplication by URL canonicalization + title/company fuzzy hash. New jobs land with status `new`.

**3. Resume state check.** On boot, the system confirms the master resume version in `resume_versions` matches the canonical timeline (0.1). If a parsed resume disagrees with LOCKED facts, it blocks generation and surfaces the conflict — this is how the Jan-2024 stale-file problem is prevented from recurring.

**4. Skill-gap and constraint screen.** Each new job runs a cheap pre-filter before expensive scoring: hard disqualifiers from the triage criteria — mandatory direct-reports requirement, deep MarTech-stack ownership (HubSpot/Braze/Marketo as core competency), band clearly senior to target, location outside Pune/Bangalore/Mumbai/remote-India, salary below floor. Disqualified jobs are kept (status `filtered`) with the reason, for auditability, not deleted.

**5. Scam screen.** Pattern detector runs the established heuristics: free or spoofed email domains in the posting, poster identity mismatched with the hiring company, implausible role scope for the band, hashtag-farm formatting. Hits are flagged `suspect` and quarantined from the queue with reasons shown.

**6. Full JD pull.** For survivors, fetch the complete JD (never score from snippets — snippet-level data consistently understates seniority requirements; this is an established operating rule). Playwright fallback for JS-rendered pages.

**7. Ranking.** Matching Engine scores (Section 10). Jobs above threshold (default 65) enter the triage queue sorted by adjusted score.

**8. Warm-path check.** Referral Engine cross-references the company against the referral list and contact graph. Warm-path jobs get a routing tag and a score bonus (Section 10). The queue visually separates WARM from COLD.

**9. Owner triage.** The human reviews the queue. Approve, skip (with reason — reasons feed the learning loop), or snooze. Nothing downstream happens without approval. This is the pause-before-submit gate from the existing Chrome-extension triage design, preserved.

**10. Resume optimization.** For approved roles: Generation Service produces a tailored variant using minimal-intervention philosophy — preserve canonical text, smallest defensible keyword changes, no rewrites without explicit instruction. Output is LaTeX diff against the master, compiled to PDF. Guardrail Validator (0.3) runs before the variant is saved.

**11. Cover letter generation.** Only when the application channel requires one or the role is Tier-1. Same validation pass.

**12. Apply.** Owner applies through the real channel (portal, email, Indeed embedded URL). The extension assists: pre-fills form fields from structured profile data **on the page the owner has open, with the owner watching**, attaches the correct variant, and logs the submission. No unattended submission, ever. RISK NOTE: some ATS portals prohibit automated filling; assist-fill on a user-attended page with per-field confirmation is the compliant posture. Where a portal blocks it, fall back to copy-paste helpers.

**13. Outreach.** For WARM roles: referral request draft to the connection. For COLD Tier-1 roles: recruiter/hiring-manager message draft (InMail or email). Drafts open in the owner's own client; the human sends. RISK NOTE: automated LinkedIn messaging violates ToS and — more importantly — mass-generated messages convert worse than specific human ones. The system drafts; it never sends on LinkedIn.

**14. Track response.** Extension and manual logging capture views, replies, rejections, interview invites into `events`. Follow-up reminders fire at configurable intervals (default: day 5 and day 12 for cold, day 3 for referral asks).

**15. Interview preparation.** On interview logged: prep packet auto-assembled — company research summary, JD-to-results-ledger mapping (which verified metric answers which likely question), STAR bank drawn only from the verified ledger, prepared answers for the known objections (2021 gap, five employers in seven years, brand-vs-performance question, no direct reports).

**16. Offer tracking.** Offers logged with comp structure. Comparison view against target band and against each other. Negotiation drafts generated on request.

**17. Learning loop.** Weekly job recomputes conversion by channel, CV variant, role archetype, and outreach template. Scoring weights and template rankings update. Skips-with-reasons refine the pre-filter.

---

# 4. AI METHODOLOGIES

Each technique, where it lives, and why it earns its place. Anything that doesn't move callbacks is listed with a reduced-scope recommendation rather than omitted, per the owner's "all" scope decision.

**4.1 Agentic AI / multi-agent design.** Used sparingly. A single orchestrator with specialized single-purpose agents beats a swarm here: Sourcing Agent (connector runs, dedupe), Analyst Agent (JD parse + score), Referral Agent (warm-path discovery), Writer Agent (variants, letters, messages), Guardrail Agent (validation), Coach Agent (interview prep). Agents communicate through the DB, not through chat transcripts — deterministic state, replayable, debuggable. Avoid free-form agent-to-agent conversation loops; they burn tokens and drift.

**4.2 RAG.** Two retrieval stores. (a) Career corpus: the master resume, verified results ledger, dossier facts, past cover letters — chunked and embedded so the Writer Agent always grounds claims in verified text. This is the primary anti-hallucination mechanism: the Writer may only assert what retrieval returns. (b) Job corpus: parsed JDs for similarity queries ("show me roles like the ones that got callbacks").

**4.3 Resume parsing.** Hybrid: deterministic LaTeX-source parsing for the owner's own files (the LaTeX master is the source of truth — parse the source, never OCR the PDF), plus LLM-assisted parsing for arbitrary uploaded resumes. Output schema: contact, timeline entries (validated against 0.1), bullets with extracted metrics, skills mapped to the taxonomy.

**4.4 Semantic search / embeddings / vector DB.** sentence-transformers locally, ChromaDB store. Used for job↔resume similarity (one scoring feature), duplicate detection across sources, and "similar past application" lookup so the Writer reuses what worked.

**4.5 Ranking model.** Phase 1: the deterministic weighted formula in Section 10 — transparent, debuggable, owner-tunable. Phase 3+: optionally learn weight adjustments from outcomes via simple logistic regression over the features (there will only be hundreds of labeled examples; anything fancier overfits). Never replace the transparent score with a black box — the owner audits scores.

**4.6 Recommendation engine.** Content-based only (single user, no collaborative signal). Recommends: roles similar to callback-producing roles, companies adjacent to referral companies, keywords appearing in high-scoring JDs but missing from the master resume (surfaced as suggestions, gated by the fabrication boundary — only skills the owner actually has).

**4.7 Prompt engineering / prompt library.** All prompts versioned in DB, editable in the dashboard. Every prompt for the Writer Agent embeds: the fabrication boundary, the minimal-intervention rule, the owner's register (terse, no filler, no AI-pattern phrasing), and the relevant retrieved facts. Prompt changes are A/B-trackable against response outcomes.

**4.8 Memory.** The DB is the memory. Structured tables beat vector-recalled chat history for facts that must be exact (dates, metrics, statuses). The vector store handles fuzzy recall (past message phrasing, JD similarity). No reliance on any chat product's built-in memory.

**4.9 Reasoning / reflection / planning / feedback loops / self-improvement.** Concretely: (a) Analyst Agent writes a short scored rationale per job — stored, so bad scores are diagnosable; (b) weekly reflection job compares predicted fit vs actual outcomes and proposes weight changes, applied only on owner approval; (c) skip-reasons become pre-filter rules after 3 occurrences of the same reason. "Self-improving" means this loop — nothing autonomous.

**4.10 Skill/keyword extraction and job classification.** spaCy NER + taxonomy match for skills; LLM classification of each JD into role archetype (Brand/Marcomm, Growth/Performance, KAM, Product Marketing, Generalist), seniority band, and management requirement (none / preferred / mandatory — mandatory triggers the disqualifier).

**4.11 Similarity scoring.** Cosine similarity resume↔JD as one feature (weight in Section 10), never the whole score — embedding similarity misses hard constraints like salary and management requirements.

**4.12 Resume and cover letter optimization.** Covered in Section 9. Governing rule restated: keyword coverage improvements within truth; measurable target is coverage of JD keywords the owner legitimately holds, not raw density.

**4.13 Recruiter message generation.** Template library seeded from the existing Awaz.ai InMail draft pattern: specific hook from the company's actual situation, one relevant verified metric, one-line ask. Hard cap ~90 words for InMail. The Writer must retrieve a company-specific fact before drafting; if research returns nothing specific, the draft is flagged "generic — strengthen hook" rather than padded.

**4.14 Interview preparation.** STAR bank generated exclusively from the verified ledger. Question prediction from JD + company research. Objection-handling cards for the four known objections (0.1 gap, tenure pattern, hybrid-identity question, no direct reports — the honest answer, not a dodge).

**4.15 Company research.** On-demand (Tier-1 roles only, to control cost): recent news, funding, leadership, product direction, Glassdoor themes. Cached 30 days. Output feeds hooks (4.13) and prep (4.14).

**4.16 Salary prediction.** Low-confidence module; label it as such in the UI. Sources: posted ranges when present, AmbitionBox/Glassdoor band data entered semi-manually, and the dossier's calibrated bands (Pune Manager 12–18 LPA, Bangalore/Mumbai 16–24 at Senior Manager pitch). Prediction shown as a range with confidence, never a point estimate.

**4.17 Application success prediction.** Phase 3+. Logistic regression on: warm/cold, channel, fit score, variant, role archetype, company size. Purpose is prioritization, not gatekeeping — it reorders the queue, it never auto-rejects.

---

# 5. CHROME EXTENSION FRAMEWORK

Manifest V3. The extension operates only on pages the owner is actively viewing. This single design decision resolves most ToS exposure: reading the DOM of a page the user has open is fundamentally different from headless crawling.

## 5.1 Capabilities

- **Capture:** one-click save of the current job posting — URL, extracted JD text, recruiter/poster name if visible on the page, company, posted date, screenshot (chrome.tabs.captureVisibleTab), owner notes field.
- **Extract:** content scripts with per-site selectors (LinkedIn Jobs, Naukri, Indeed, Wellfound, Greenhouse, Lever, Ashby, generic fallback via readability parsing). Selector maps versioned in the backend and hot-updated, because job sites change DOM monthly.
- **Triage overlay:** injects the existing apply/skip criteria as a verdict badge on job pages — score, disqualifier hits, scam flags — computed by a call to the local backend. This is the productization of the triage prompt already designed in a prior session.
- **Assist-fill:** on application forms, per-field suggested values from the structured profile; owner clicks each field to accept. No bulk auto-submit. The pause-before-submit gate renders as a checklist (right CV variant attached? cover letter needed? tracker entry created?) before the owner presses the site's own submit button.
- **Attach helper:** surfaces the correct tailored PDF for this job (fetched from the backend) in a picker.
- **Message drafts:** on a recruiter's profile page, requests a draft from the backend and places it in a copy panel. Owner pastes and sends manually.
- **Sync:** everything captured posts to `localhost:8000` over the authenticated channel; WebSocket pushes tracker updates back (e.g., "already applied to this company 12 days ago" warning on page load).

## 5.2 Architecture

```
extension/
├── manifest.json          (MV3, permissions: activeTab, storage,
│                           scripting, host perms per job site,
│                           localhost:8000)
├── background.js          (service worker: auth token, message
│                           routing, backend API client, screenshot)
├── content/
│   ├── router.js          (detect site, load selector map)
│   ├── extractors/        (per-site DOM extraction modules)
│   ├── overlay.js         (triage badge, dedupe warning)
│   └── assist_fill.js     (field mapping + per-field accept UI)
├── popup/                 (quick capture, today's queue, sync status)
└── options/               (backend URL, token, per-site toggles)
```

RISK REGISTER for this component: (1) LinkedIn detection of DOM-reading extensions is possible though enforcement targets scraping-at-scale; mitigation is human-speed, user-attended operation and no background crawling. (2) Selector rot; mitigation is server-side selector maps. (3) Assist-fill on portals that prohibit automation; mitigation is per-field human confirmation and a per-site disable toggle, defaulting off for known-hostile ATSes (Workday).

---

# 6. JOB SOURCES (CONNECTOR LAYER)

## 6.1 Connector interface

Every source implements: `fetch(criteria) -> list[RawPosting]`, `normalize(raw) -> JobPosting`, `health() -> status`. Registered via a plugins folder; adding a portal = one new module + config entry. JobPosting schema: `{source, source_id, url, title, company, location, remote_flag, salary_min/max/currency, posted_at, jd_text, jd_html, poster_name, apply_url, raw}`.

## 6.2 Source-by-source strategy

| Source | Method | Notes |
|---|---|---|
| Indeed | Existing MCP-style API access pattern | Proven workflow: separate queries per title per city, never combined strings; always pull full job details before scoring; apply URLs follow `https://to.indeed.com/[job_id]`; connector cannot submit — apply via embedded URL. Port this exact discipline. |
| LinkedIn Jobs | Extension capture only | No API, no scraping. Owner browses; extension captures what's on screen. Highest-value source, highest ToS sensitivity. |
| Naukri | Extension capture + RSS email alerts parsed from the owner's inbox | Naukri actively blocks scrapers. Email-alert parsing is clean and reliable. |
| Wellfound | Extension capture | Startup coverage. |
| Greenhouse / Lever / Ashby | Public JSON endpoints | All three expose public board APIs per company (`boards-api.greenhouse.io`, `api.lever.co`, Ashby posting API). Iterate the referral company list against these — this is the cleanest programmatic source in the whole system and the backbone of Section 8. |
| Y Combinator / Work at a Startup | Extension capture | |
| RemoteOK / We Work Remotely / Himalayas | Public feeds/APIs | Straightforward. |
| Google Jobs / Glassdoor / Monster / Foundit / Cutshort / Instahyre | Extension capture + email alerts | No reliable public APIs; do not build scrapers. |
| Company career pages | Playwright fetch, owner-triggered, public pages | For JS-rendered pages (Amazon careers returns an empty shell to plain fetch; use parameterized search URLs; individual job IDs go stale fast — established finding). |
| Email alerts (all portals) | IMAP parser on a dedicated alerts label | Underrated: every portal will push jobs to email; parsing them is ToS-clean and near-free. Build this early. |

## 6.3 Adding future portals
Checklist: does it have a public API or feed? → API connector. Does it email alerts? → IMAP parser rule. Otherwise → extension selector map only. Never headless-scrape authenticated portals; that rule is architectural, not advisory.

---

# 7. REFERRAL COMPANY WORKFLOW (PRIORITY 1 MODULE)

This module attacks the diagnosed bottleneck and ships before anything in Section 9–11 beyond basics.

## 7.1 Data model
`companies` gains: `referral_flag`, `careers_api_type` (greenhouse/lever/ashby/custom), `careers_url`. `contacts`: name, company, role, relationship (1st/2nd degree, alumni, former colleague, community), source, strength (1–5), last_touch, notes. `referrals`: contact_id, job_id, status (identified → asked → intro_made → applied_with_referral → response), asked_at, response_at, notes.

## 7.2 Flow
1. **Import.** CSV/manual import of the existing referral company list. LinkedIn connection export (the official CSV export from LinkedIn settings — ToS-clean) imported into `contacts`.
2. **Openings sweep.** Nightly, every referral company with a Greenhouse/Lever/Ashby board is queried programmatically; others get a weekly owner-triggered Playwright fetch of the public careers page.
3. **Match + rank.** Openings scored by the standard engine, then re-ranked by referral leverage: `priority = fit_score × (1 + 0.3 × path_strength)` where path_strength derives from the strongest contact at that company.
4. **Path surfacing.** For each opening: strongest contact, relationship context, suggested ask type (direct referral request / intro request / informational chat first). Where no contact exists but the company is high-value, the module suggests adjacent paths (alumni of MIT ADT / DAVV, former agency colleagues — populated from contacts data, never scraped).
5. **Ask drafts.** Referral request messages generated per 4.13 rules: specific, short, one verified metric, explicit small ask. Owner sends.
6. **Tracking.** Status board (kanban) per referral. Follow-up reminder at day 3. Response outcomes feed the analytics loop — this is where the callbacks-per-week KPI is expected to move.

---

# 8. RESUME INTELLIGENCE

## 8.1 Source of truth
The LaTeX master (Overleaf-compatible, two-page, single-column, Helvetica, `\hyphenpenalty=10000` + `\sloppy`). All variants are diffs against the master, compiled via a local TeX Live install or ReportLab fallback for quick PDFs. The master embeds the canonical timeline (0.1); the parser validates every compile against it.

## 8.2 Review pipeline (per target JD)
1. **ATS compatibility score.** Deterministic local checks: parseable text layer, no tables/columns/graphics in the content flow, standard section headers, contact block parseability, date format consistency. Score 0–100. Note on third-party checkers: a prior generic checker returned a false-flag 70; commercially biased tools are not trusted — manual keyword analysis governs. Encode that skepticism: the internal score explains every deduction.
2. **Keyword gap analysis.** JD keywords vs resume, intersected with the verified skills list. Three buckets: covered / legitimately addable (owner has the skill, word absent) / not addable (fabrication boundary). Only bucket 2 generates suggestions. Precedent: "lifestyle" was the single safe addition for the Scapia role — that's the calibration level expected.
3. **Bullet strength audit.** Flags: no metric, no outcome, passive construction, orphaned skill claims (skill listed with no supporting bullet — the "team leadership in skills line with no bullet" problem from the dossier is the canonical example; the auditor must catch exactly that class).
4. **Quantification suggestions.** Only from the verified ledger or by asking the owner for the number. Never invented.
5. **Grammar/readability.** LanguageTool locally; human register preserved — the anti-AI-pattern pass removes stock transitions, buzzword stacks, inflation.

## 8.3 Variant strategy
Maintain master + four standing variants: Brand/Marcomm, Growth/Performance, KAM, plus role-specific one-offs generated on demand. "Startup/Remote/Enterprise/Recruiter/ATS versions" from the original spec collapse into these — an "ATS version" separate from the real resume is an anti-pattern; every variant is ATS-clean by construction. Each variant stores: diff, target archetype, keyword coverage %, guardrail-validation pass, and its live conversion stats.

---

# 9. JOB MATCHING ENGINE

## 9.1 Hard gates (pass/fail before scoring)
Mandatory people management → fail (until 0.5 direct-report question resolves). Core-competency MarTech stack owner doesn't hold → fail. Salary ceiling below floor → fail. Location outside Pune/Bangalore/Mumbai/remote-India → fail. Scam flags → quarantine. Seniority ≥ Director band → fail (reach roles at Senior Manager band pass with a "reach" tag).

## 9.2 Weighted score (0–100)

```
score = 28 × skills_match          (taxonomy overlap, weighted by JD emphasis)
      + 18 × experience_fit        (years + archetype match; 7 yrs vs JD ask)
      + 14 × semantic_similarity   (embedding cosine, resume↔JD)
      + 12 × industry_fit          (EdTech/FMCG/D2C/hospitality/agency/retail = 1.0,
                                    adjacent = 0.6, foreign = 0.2)
      + 10 × salary_fit            (posted range vs target band; unknown = 0.5)
      +  8 × location_fit          (Pune 1.0, remote 1.0, Blr/Mum 0.8)
      +  6 × company_signal        (funding/stability/glassdoor, when researched)
      +  4 × education_fit         (MBA-required roles score 0 here, flagged)
      = base_score

adjusted = base_score × (1 + 0.30 × warm_path) − seniority_stretch_penalty(0–8)
```

Culture fit from the original spec is dropped as a scored feature — unmeasurable from a JD, false precision — and replaced by `company_signal` plus a free-text analyst note. ATS score is a property of the resume variant, not the job, so it lives in Section 8, not here. Weights are settings-table values; the Phase-3 learning loop proposes changes, owner approves.

## 9.3 Output per job
Score, sub-scores, gate results, warm/cold tag, one-paragraph analyst verdict in the owner's preferred format (honest, terse, names the risk), apply link.

---

# 10. PERSONALIZED APPLICATION GENERATOR

All ten artifact types from the spec, one generation service, shared rules: grounded in RAG over the verified corpus, guardrail-validated, register-matched (terse, specific, no filler, no AI-pattern phrasing), human sends.

- **Resume modifications** — Section 8; minimal intervention.
- **Cover letters** — 3 short paragraphs max: specific hook, two mapped proof points from the ledger, direct close. Gaps acknowledged in one clause when material (Siemens precedent: internal-comms and healthcare-depth gaps were flagged, not hidden).
- **LinkedIn messages / recruiter emails / HR DMs** — 4.13 rules; Awaz.ai InMail as the seed template.
- **Referral requests** — Section 7; smallest viable ask.
- **Cold outreach** — permitted for Tier-1 only; the system caps cold outreach volume (default 5/week) because quality collapses with volume and the channel diagnosis says volume isn't the fix.
- **Follow-ups** — day-5/day-12 cold, day-3 referral; one follow-up maximum per thread unless a reply occurred.
- **Thank-you notes** — post-interview, references one specific conversation point (owner supplies it in one line; system drafts around it).
- **Negotiation drafts** — anchored to researched band + competing-process status; the dossier's rule applies: always have a second active process when negotiating.

---

# 11. DASHBOARD DESIGN

Localhost SPA, professional SaaS feel, dark mode default (note: the owner separately rejected a dashboard aesthetic for his public portfolio — that rejection applies to the portfolio site, not this internal tool).

**Overview.** This week's KPIs: callbacks, referral conversations, interviews — deliberately not "applications sent" as the hero number. Queue depth, pending follow-ups, upcoming interviews.
**Job Feed.** Triaged queue, WARM/COLD split, score chips, gate/scam flags, one-click approve/skip-with-reason/snooze.
**AI Recommendations.** Similar-to-callback roles, keyword suggestions (bucket-2 only), weight-change proposals awaiting approval.
**Resume Center / Versions.** Master + variants, diff viewer, keyword coverage, per-variant conversion stats, compile-to-PDF.
**Application Tracker.** Pipeline kanban: applied → viewed → replied → interview → offer/rejected. Timeline per application.
**Referral Tracker.** Section 7 board.
**Recruiter CRM.** Contacts, last touch, thread history, next action.
**Interview Tracker.** Schedule, prep packet per interview, post-mortem notes.
**Analytics.** Funnel by channel/variant/archetype, response-time distributions, weekly cohort chart, export.
**Settings.** Weights, thresholds, follow-up cadence, connector configs, API keys, per-site extension toggles.
**Prompt Library.** Versioned prompts, edit + test bench.
**Documents.** Generated artifacts, filterable, guardrail status visible.
**AI Chat.** Context-aware chat over the DB ("why did the GitHub role score 62?").
**Notifications / Reports.** Digest config; weekly PDF/CSV report.

**Dashboard features** (all from spec, implementation notes): dark mode (Tailwind class strategy), filtering/sorting/search (server-side over SQLite FTS5), charts (Recharts), calendar (interview + follow-up due dates), kanban (dnd-kit), pipeline, resume comparison (LaTeX diff render), application timeline, company/interview notes, duplicate detection (URL canonical + fuzzy title-company hash, surfaced not silent), export/import (CSV + full JSON), backup/restore (SQLite file snapshot, nightly, 14 retained), auto-sync (scheduler status widget), keyboard shortcuts (j/k queue nav, a approve, s skip, / search).

---

# 12. LOCALHOST SETUP

```
pipeline-os/
├── backend/
│   ├── app/
│   │   ├── main.py, api/ (routers), services/ (connectors, parser,
│   │   │   matching, generation, guardrail, referral, analytics),
│   │   ├── models/ (SQLAlchemy), schemas/ (Pydantic), prompts/ (seed)
│   │   └── core/ (config, auth, logging, scheduler)
│   ├── data/ (sqlite db, chroma/, resumes/, jds/, screenshots/, backups/)
│   ├── tests/
│   └── pyproject.toml
├── frontend/ (Vite + React + TS + Tailwind)
├── extension/ (Section 5.2)
├── scripts/ (setup.sh, backup.sh, seed.py — seeds Section 0 ground truth)
├── .env.example  (ANTHROPIC_API_KEY, OPENAI_API_KEY optional,
│                  SMTP_*, IMAP_*, BEARER_TOKEN auto-generated,
│                  DB_PATH, EMBED_MODEL, TZ=Asia/Kolkata)
├── Makefile      (make setup / dev / test / backup / seed)
└── docker-compose.yml (optional; native run is fine single-user)
```

Startup: `make setup` (venv, pip install, npm install, extension build, DB migrate, seed ground truth) → `make dev` (uvicorn :8000 + vite :5173) → load unpacked extension → paste token. Dependencies: Python 3.12, Node 20, TeX Live (or skip; ReportLab fallback), Playwright browsers.

Seed script is important: it loads Section 0 (timeline, ledger, boundaries, skills taxonomy, disqualifiers, scam heuristics, prompt seeds) into the DB so the guardrails are data, not code comments.

---

# 13. TECH STACK RECOMMENDATION

**Chosen: Python + FastAPI · React (Vite) · SQLite→Postgres path · ChromaDB · Playwright · Claude primary LLM · light custom orchestration (no LangChain).**

Reasoning against the alternatives in the spec: Python over Node for backend because the NLP stack (spaCy, sentence-transformers) is Python-native and the owner's existing tooling (ReportLab, LaTeX pipeline) is Python-side; FastAPI over Express for typed schemas shared with Pydantic validation. React+Vite over Next.js because there's no SSR/SEO need on localhost — Next adds complexity for nothing; Vue is fine but React's component ecosystem (dnd-kit, Recharts) is deeper. SQLite over Postgres/Supabase at Phase 1: single user, zero ops, file-level backup; SQLAlchemy keeps the Postgres door open, Supabase only if this ever goes multi-device. Playwright over Selenium: better JS-heavy page handling, built-in waiting, cleaner API. LangGraph/LangChain skipped: six agents with DB-mediated state is ~500 lines of plain Python; framework abstraction costs more than it saves at this scale and makes the guardrail layer harder to audit. Claude primary for long-context resume/JD work and register control; OpenAI or Gemini as configured fallbacks — the orchestration module is provider-agnostic by design.

---

# 14. FUTURE AI FEATURES (Phase 4+)

Interview simulator (text first; voice via speech APIs later), AI recruiter simulator (adversarial screen-call practice seeded with the four known objections), offer comparison matrix, salary negotiation coach (grounded in researched bands, never bluffing), career roadmap tracker (the dossier's 6/12-month plan as living checkboxes: MarTech depth pick, SQL basics, people-management input, LinkedIn cadence, portfolio publication — the portfolio is currently blocked on LinkedIn date consistency, now unblocked by the May 2024 resolution), skill-learning recommendations from aggregated JD gap analysis (bucket-3 keywords ranked by frequency — this is the data-driven answer to "which skill closes the most doors"), LinkedIn profile optimizer (headline, featured section with award assets, about-section in owner's voice), networking planner (5 DMs/week cadence from the dossier, tracked), portfolio analyzer, cold outreach planner (capped, quality-scored), referral optimization (path-strength modeling as contact data accumulates). GitHub analyzer from the spec: skipped — irrelevant to a marketing career; noted for completeness.

---

# 15. SECURITY

Credentials in OS keychain via `keyring` (LLM keys, SMTP/IMAP), never in the DB or repo; `.env` gitignored with `.env.example` committed. Localhost binding 127.0.0.1 only; bearer token on every request (blocks cross-site localhost attacks from malicious pages). Rate limiting: outbound LLM calls budgeted (daily token cap with dashboard meter); connector fetches politeness-limited (1 req/2s per domain, exponential backoff, honor robots.txt on public fetches). Encryption: SQLite via SQLCipher optional — recommended since the DB holds contact PII and salary data; filesystem backups encrypted with age. Privacy: all personal data local; the only egress is LLM API calls — prompts should exclude third-party contact PII where the draft doesn't need it (name only, never scraped emails). Permission handling: extension requests minimum host permissions, per-site toggles, activeTab over broad host access wherever possible. Audit logging: `events` table is append-only; every generated artifact stores its prompt hash and guardrail result; every outbound action logs timestamp + channel — this doubles as the analytics substrate.

---

# 16. DEVELOPMENT ROADMAP

**Phase 1 — MVP (weeks 1–3).** DB + seed script with Section 0 ground truth. Referral module core (7.1–7.3: import, Greenhouse/Lever/Ashby sweep, priority ranking). Application tracker + events log. Manual job entry + extension capture (LinkedIn/Naukri/Indeed selectors). Matching engine with static weights. Basic dashboard (Feed, Tracker, Referrals). *Milestone: every current opportunity in one system; first referral asks sent with tracked status.*

**Phase 2 — Assisted workflow (weeks 4–6).** Generation service + guardrail validator. Resume variant pipeline (LaTeX diff + compile). Message drafting. Assist-fill + pause-gate in extension. IMAP alert parser. Follow-up reminders. *Milestone: full apply loop under 15 minutes per Tier-1 role, all artifacts validated.*

**Phase 3 — Intelligence (weeks 7–9).** Analytics engine + weekly report. Skip-reason learning → pre-filter rules. Weight-tuning proposals. Interview prep packets. Company research module. *Milestone: first data-backed answer to "which channel and variant convert."*

**Phase 4 — Orchestration & extras (weeks 10+).** Agent formalization, success prediction, simulators, roadmap tracker, salary modules. *Milestone: system runs on a 30-min/day owner budget.*

**Phase 5 — Production hardening.** SQLCipher, backup automation verification, selector-map update workflow, optional Supabase migration if multi-device is wanted.

Sequencing rationale: referrals before generation, tracking before optimization — the build order mirrors the channel diagnosis (0.4). A tool that drafts beautiful cover letters for a dead channel is Phase-2 polish on a Phase-1 mistake; hence referrals ship first.

---

# 17. HANDOVER NOTES FOR THE RECEIVING AI

1. **Section 0 is law.** Do not re-derive the owner's history from any resume file you're shown; validate files against 0.1. If a document conflicts with Section 0, the document is stale.
2. **The metric is callbacks and referral conversations per week.** If a proposed feature increases application volume without a plausible callback mechanism, decline it and say why.
3. **The guardrail validator is not optional middleware.** Every generated artifact passes fabrication-boundary checks before the owner sees it. Fail closed.
4. **Owner interaction style:** terse, directive, expects constraints and uncomfortable truths first, catches inconsistencies fast, will reject recommendations that violate his stated constraints (no career break, no dashboard-aesthetic portfolio, no invented facts). Tag facts vs inferences vs guesses. Don't pad.
5. **Known open items you will need to chase:** canonical salary floor (0.5), direct-report confirmation (0.5), international eligibility, whether the LinkedIn profile now reflects the May 2024 timeline (prerequisite for portfolio publication).
6. **ToS-sensitive components** (LinkedIn interaction, assist-fill, Playwright fetches) ship with the mitigations written into Sections 5–7. Do not "improve" them into unattended automation; that trade was considered and rejected deliberately, both on ToS risk and on conversion logic (mass outreach converts worse).
7. **Existing assets to reuse, not rebuild:** Indeed query discipline (6.2), Chrome-extension triage criteria and pause-gate, Awaz.ai InMail template pattern, scam heuristics, LaTeX CV master and its formatting rules, the four known recruiter objections with prepared framings.
8. **Where multiple approaches existed, choices and tradeoffs are documented inline** (13 for stack, 4.5 for ranking, 9.2 for scoring design, 6.2 per source). Change them only with a stated reason logged in the repo.

*End of handover.*
