#!/usr/bin/env python3
"""Seed the database with Section 0 ground truth (CLAUDE.md) and the four
live application processes on record. Idempotent: safe to re-run, existing
rows are matched by natural key and left alone (settings values are refreshed).

Run via `make seed` (from pipeline-os/) or `python scripts/seed.py`.
"""
import datetime as dt
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from app.core.db import SessionLocal, init_db  # noqa: E402
from app.models import Application, ApplicationEvent, Company, Contact, Setting  # noqa: E402

GROUND_TRUTH: dict[str, dict] = {
    "career_timeline": {
        "roles": [
            {"title": "Key Account Manager (Marketing)", "company": "PHN Technology Pvt Ltd", "start": "2025-01", "end": "2026-05"},
            {"title": "Senior Marketing Communication Executive", "company": "Knowledge Units", "start": "2024-05", "end": "2024-10"},
            {"title": "Social Media Manager", "company": "Pixelfox", "start": "2022-11", "end": "2024-05"},
            {"title": "Social Media Strategist", "company": "Brand Aura", "start": "2021-11", "end": "2022-10"},
            {"title": "Social Media & Client Relations Manager", "company": "Impetus Advertising", "start": "2019-01", "end": "2021-03"},
        ],
        "education": [
            {"degree": "BBA", "school": "DAVV Indore", "years": "2021-2024"},
            {"degree": "B.Tech", "school": "MIT ADT University Pune", "years": "2017-2021"},
        ],
        "known_gap": "Mar 2021 - Nov 2021 (~7 months): B.Tech completion / BBA start transition.",
        "note": "May 2024 Pixelfox->Knowledge Units transition is canonical. Any source showing Jan 2024 is a deprecated stale file and must not be used.",
    },
    "verified_metrics_ledger": {
        "metrics": [
            "Barukas (US D2C): CPA $40 -> $13, 68% reduction, Meta Ads.",
            "Learnovate Healthcare (UAE): CPL AED 92 -> AED 9.62, 90% reduction; 460% lead growth at 16% lower spend.",
            "ITESKUL: 51 Google Ads campaigns from zero across 5 languages; 5,599 qualified leads; ~INR 2.06 Cr estimated revenue; best CPL INR 48.",
            "ITC Bingo Mad Angles AI Meme Gallery: 50.7M reach, 51.9M impressions, 5.6M engagements, 5,346 entries, 31.6M views, INR 17L earned PR.",
            "Westin Pune: 5.5M FB reach (+88% YoY), 8.6M IG reach (+317%), 255% profile visit growth.",
            "Knowledge Units cross-account: 30% CPA cut in 6 months; conversion rate tripled across 8 A/B tests; 90-day retention +15%.",
            "PHN Technology: portfolio +45% YoY, multi-year renewal +80%, closed a 40% adoption gap, Director Summit with 50+ decision makers.",
        ],
        "caution_flags": "PHN's 45%/80%/40% figures have no baseline on file. Usable in bullets, never as bolded hero claims until baselines are supplied.",
        "awards": [
            "DIGIES Gold + two Silvers (ITC Bingo)",
            "Trendies Gold and Digixx Silver (ITC Bingo)",
            "Afaqs Foxglove Gold for the Phoenix Citadel Mall launch (NOT Westin Pune -- a prior document misattributed this)",
            "PHN Award of Excellence",
        ],
    },
    "fabrication_boundary": {
        "rules": [
            "No invented direct reports or team-leadership claims. None are on file.",
            "No tool claims beyond the verified stack (see verified_skills). No HubSpot/Salesforce/Braze/Marketo/SQL.",
            "No title changes on any generated resume. Real titles only.",
            "No invented work to cover the Mar-Nov 2021 gap.",
            "PHN runs programs in IIT/NIT/IIIT Centre of Excellence labs -- never imply IIT accreditation. Say 'COE labs.'",
            "Reframing real work in a target role's vocabulary is allowed. Adding facts is not.",
        ]
    },
    "verified_skills": {
        "skills": [
            "Meta Ads", "Google Ads (Search/Display/PMax)", "GA4", "GTM", "Looker Studio",
            "Tableau", "Asana", "JIRA", "Hootsuite", "Sprout Social", "WordPress",
            "Click-to-WhatsApp", "email marketing",
        ],
        "disqualifying_stack": ["HubSpot", "Salesforce", "Braze", "Marketo", "SQL"],
    },
    "salary_bands": {
        "floor_lpa": 12,
        "target_min_lpa": 14,
        "target_max_lpa": 18,
        "note": "Historical figures conflict (Indeed profile floor vs a 12 LPA dossier figure vs session targets). Default assumption until owner confirms: 12 LPA floor, 14-18 LPA target for Manager roles. Bangalore/Mumbai Senior Manager pitch: 16-24 LPA.",
        "confirmed": False,
    },
    "open_inputs": {
        "items": [
            "Canonical salary floor -- confirm one number (see salary_bands).",
            "Direct-report history -- company + headcount, if any (relaxes fabrication boundary rule 1 for that specific claim only).",
            "International work eligibility / visa status -- unconfirmed.",
            "Whether LinkedIn now reflects the May 2024 timeline (prerequisite for portfolio publication).",
        ]
    },
}


def seed_ground_truth(db) -> None:
    for key, value in GROUND_TRUTH.items():
        row = db.get(Setting, key)
        if row:
            row.value = value
        else:
            db.add(Setting(key=key, value=value))
    db.commit()
    print(f"Seeded {len(GROUND_TRUTH)} ground-truth settings keys.")


def get_or_create_company(db, name: str, **kwargs) -> Company:
    company = db.query(Company).filter(Company.name == name).first()
    if company:
        return company
    company = Company(name=name, **kwargs)
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


def get_or_create_contact(db, name: str, company: Company, **kwargs) -> Contact:
    contact = (
        db.query(Contact).filter(Contact.name == name, Contact.company_id == company.id).first()
    )
    if contact:
        return contact
    contact = Contact(name=name, company_id=company.id, **kwargs)
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


def get_or_create_application(db, company_name: str, role_title: str, **kwargs) -> tuple[Application, bool]:
    existing = (
        db.query(Application)
        .filter(Application.company_name == company_name, Application.role_title == role_title)
        .first()
    )
    if existing:
        return existing, False
    application = Application(company_name=company_name, role_title=role_title, **kwargs)
    db.add(application)
    db.commit()
    db.refresh(application)
    return application, True


def days_ago(n: int) -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=n)


def seed_live_processes(db) -> None:
    # --- Zensciences ---------------------------------------------------
    zen = get_or_create_company(db, "Zensciences", notes="Direct application. Two interview rounds completed.")
    mahima = get_or_create_contact(db, "Mahima", zen, role="Interviewer/HR contact", relationship_type="recruiter")
    arshitha = get_or_create_contact(db, "Arshitha", zen, role="HR contact (cc)", relationship_type="recruiter")
    zen_app, created = get_or_create_application(
        db,
        "Zensciences",
        "Marketing role (title not confirmed -- update in tracker)",
        channel="cold_apply",
        primary_contact_id=mahima.id,
        status="interview",
        applied_at=days_ago(23),
        notes="2 interview rounds done. Thank-you to Mahima (cc Arshitha) is overdue.",
    )
    if created:
        db.add_all([
            ApplicationEvent(application_id=zen_app.id, event_type="applied", event_at=days_ago(23)),
            ApplicationEvent(application_id=zen_app.id, event_type="interview_round", event_at=days_ago(13), contact_id=mahima.id, note="Round 1"),
            ApplicationEvent(
                application_id=zen_app.id,
                event_type="interview_round",
                event_at=days_ago(3),
                contact_id=mahima.id,
                cc_contact_id=arshitha.id,
                note="Round 2",
            ),
        ])
        db.commit()

    # --- Aristok Technologies -------------------------------------------
    aristok = get_or_create_company(db, "Aristok Technologies", notes="Direct application.")
    abhilasha = get_or_create_contact(db, "Abhilasha Lal", aristok, role="Recruiter/HR", relationship_type="recruiter")
    malay = get_or_create_contact(db, "Malay Sheth", aristok, role="Hiring manager", relationship_type="interviewer")
    aristok_app, created = get_or_create_application(
        db,
        "Aristok Technologies",
        "Manager, Amazon & Quick Commerce Ads",
        channel="cold_apply",
        primary_contact_id=abhilasha.id,
        status="interview",
        applied_at=days_ago(18),
        notes="Interviewed with Malay Sheth. Follow-up owed to recruiter Abhilasha Lal.",
    )
    if created:
        db.add_all([
            ApplicationEvent(application_id=aristok_app.id, event_type="applied", event_at=days_ago(18)),
            ApplicationEvent(application_id=aristok_app.id, event_type="interview_round", event_at=days_ago(6), contact_id=malay.id),
            ApplicationEvent(application_id=aristok_app.id, event_type="thank_you_sent", event_at=days_ago(5), contact_id=malay.id),
        ])
        db.commit()

    # --- WorldEmp ---------------------------------------------------------
    worldemp = get_or_create_company(db, "WorldEmp", notes="Direct application. Went silent after CTC discussion.")
    leena = get_or_create_contact(db, "Leena Fernandes", worldemp, role="Recruiter/HR", relationship_type="recruiter")
    worldemp_app, created = get_or_create_application(
        db,
        "WorldEmp",
        "Marketing Specialist",
        channel="cold_apply",
        primary_contact_id=leena.id,
        status="replied",
        applied_at=days_ago(44),
        notes="Silent since the CTC discussion. Follow-up owed to Leena Fernandes.",
    )
    if created:
        db.add_all([
            ApplicationEvent(application_id=worldemp_app.id, event_type="applied", event_at=days_ago(44)),
            ApplicationEvent(application_id=worldemp_app.id, event_type="interview_round", event_at=days_ago(32), contact_id=leena.id),
            ApplicationEvent(application_id=worldemp_app.id, event_type="ctc_discussion", event_at=days_ago(18), contact_id=leena.id),
        ])
        db.commit()

    # --- Amura Marketing Technologies -------------------------------------
    amura = get_or_create_company(db, "Amura Marketing Technologies", notes="Direct application.")
    santoshi = get_or_create_contact(db, "Santoshi Sarang", amura, role="Recruiter/HR", relationship_type="recruiter")
    amura_app, created = get_or_create_application(
        db,
        "Amura Marketing Technologies",
        "Manager, Marketing Account Management",
        channel="cold_apply",
        primary_contact_id=santoshi.id,
        status="applied",
        applied_at=days_ago(10),
        notes="Follow-up owed to Santoshi Sarang.",
    )
    if created:
        db.add(ApplicationEvent(application_id=amura_app.id, event_type="applied", event_at=days_ago(10)))
        db.commit()

    print("Seeded 4 live application processes (Zensciences, Aristok Technologies, WorldEmp, Amura Marketing Technologies).")


def main() -> None:
    init_db()
    db = SessionLocal()
    try:
        seed_ground_truth(db)
        seed_live_processes(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
