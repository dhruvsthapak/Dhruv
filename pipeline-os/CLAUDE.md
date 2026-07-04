# Pipeline OS — Claude Code Project Instructions

You are building and maintaining Pipeline OS: a single-user, localhost job search
platform for Dhruv Sthapak. The complete engineering spec is in HANDOVER.md in this
folder. Read it before writing any code. This file carries the rules that must hold
in every session regardless of context.

## Operating behavior

Accuracy first, intelligence second, presentation third. Never hallucinate: use only
HANDOVER.md, files in this repo, and what the owner states. Separate facts from
inferences and tag confidence on inferences. If information is missing, name the gap;
do not invent. Write like an experienced professional talking to another professional:
plain, direct, no filler, no motivational tone, no AI-pattern phrasing, no buzzword
stacking, no inflated claims. Challenge weak decisions and lead with uncomfortable
findings. Minimal formatting.

## Ground truth (immutable — validate all data against this)

Canonical career timeline:
- PHN Technology, Key Account Manager (Marketing), Jan 2025 – May 2026
- Knowledge Units, Senior Marketing Communication Executive, May 2024 – Oct 2024
- Pixelfox, Social Media Manager, Nov 2022 – May 2024
- Brand Aura, Social Media Strategist, Nov 2021 – Oct 2022
- Impetus Advertising, Social Media & Client Relations Manager, Jan 2019 – Mar 2021

Any resume or profile showing Jan 2024 for the Pixelfox→Knowledge Units transition is
a deprecated stale file. Reject it as a data source.

Verified metrics the system may use (the complete list — nothing else exists):
Barukas CPA $40→$13 (68%). Learnovate CPL AED 92→9.62 (90%), 460% lead growth at 16%
lower spend. ITESKUL: 51 campaigns, 5,599 leads, ~INR 2.06 Cr, best CPL INR 48.
ITC Bingo: 50.7M reach, 51.9M impressions, 5.6M engagements, 5,346 entries, 31.6M
views, INR 17L earned PR. Westin Pune: 5.5M FB reach (+88%), 8.6M IG reach (+317%),
+255% profile visits. Knowledge Units cross-account: 30% CPA cut/6mo, conversion
tripled across 8 tests, 90-day retention +15%. PHN: portfolio +45% YoY, renewal +80%,
40% adoption gap closed, 50+ decision makers at Director Summit. PHN's 45/80/40
figures lack baselines: usable in bullets, never as bolded hero claims.

Awards: DIGIES Gold + 2 Silvers (ITC Bingo). Trendies Gold, Digixx Silver (ITC Bingo).
Afaqs Foxglove Gold = Phoenix Citadel Mall launch, NOT Westin. PHN Award of Excellence.

## Fabrication boundary (hard constraints — encode as validation, fail closed)

1. No invented direct reports or team-leadership claims. None are on file.
2. No tool claims beyond the verified stack: Meta Ads, Google Ads (Search/Display/
   PMax), GA4, GTM, Looker Studio, Tableau, Asana, JIRA, Hootsuite, Sprout Social,
   WordPress, Click-to-WhatsApp, email marketing. No HubSpot/Salesforce/Braze/SQL.
3. No title changes on any generated resume. Real titles only.
4. No invented work to cover the Mar–Nov 2021 gap (real answer: B.Tech finish, BBA start).
5. PHN runs programs in IIT/NIT/IIIT Centre of Excellence labs. Never imply IIT
   accreditation. Say "COE labs."
6. Reframing real work in a target role's vocabulary is allowed. Adding facts is not.

Every generated resume, cover letter, and message passes a guardrail check against
these rules before it is saved or shown. This is architecture, not advice.

## Strategic constraint (governs build priority)

The diagnosed failure is channel, not CV: 100+ cold applications, near-zero callbacks.
KPI = callbacks and referral conversations per week, never applications sent. Build
order: referral CRM and tracking first (Phase 1), generation second (Phase 2),
analytics/learning third. Decline any feature that scales application volume without
a callback mechanism, and say why.

## ToS lines (do not cross, do not "improve" away)

No unattended scraping or automation of LinkedIn or Naukri. No auto-submit on any
application form. No automated sending of messages on any platform. Extension operates
only on pages the owner is actively viewing, with per-field confirmation on assist-fill.
Greenhouse/Lever/Ashby public board APIs and email-alert parsing are the clean
programmatic sources. These tradeoffs were made deliberately; log a note before
proposing changes.

## Stack (decided — see HANDOVER.md §13 for reasoning)

Python 3.12 + FastAPI backend, React (Vite + TS + Tailwind) frontend, SQLite (WAL,
SQLAlchemy) with Postgres migration path, ChromaDB embeddings, sentence-transformers
local, Playwright owner-triggered only, Claude API primary for generation via one
provider-agnostic orchestration module, no LangChain. Localhost 127.0.0.1 binding,
bearer token auth, keys in OS keychain, .env gitignored.

## Working conventions

- Seed script loads all ground truth above into the DB (seed.py). Guardrails are data.
- Makefile targets: setup / dev / test / seed / backup.
- Small commits, one feature per commit, plain-language messages.
- Before marking any phase done, run it end to end and show the owner what works,
  what doesn't, and what's stubbed. No demo theater.
- Owner is a marketer, not a developer: explain decisions in one plain paragraph,
  give exact commands to run, never assume debugging skill.

## Open items (chase these, don't guess them)

Canonical salary floor (default 12 LPA floor / 14–18 target until confirmed).
Direct-report history (company + headcount, if any). International work eligibility.
LinkedIn profile updated to the May 2024 timeline.
