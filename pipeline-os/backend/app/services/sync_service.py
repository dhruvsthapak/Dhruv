from __future__ import annotations

import logging
import time

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models import CareersApiType, Company, Job
from app.services.connectors import ashby, greenhouse, lever
from app.services.matching import score_job

logger = logging.getLogger(__name__)

CONNECTORS = {
    CareersApiType.greenhouse: greenhouse.fetch,
    CareersApiType.lever: lever.fetch,
    CareersApiType.ashby: ashby.fetch,
}


def sync_referral_companies(db: Session) -> dict:
    """Sweep every referral company with a public board API (7.2.2). Custom/none
    boards are skipped here — those get an owner-triggered Playwright fetch in
    Phase 2, per HANDOVER 6.2/6.3."""
    companies = (
        db.query(Company)
        .filter(Company.referral_flag.is_(True))
        .filter(Company.careers_api_type.in_(list(CONNECTORS.keys())))
        .all()
    )

    created = 0
    updated = 0
    skipped_no_token = 0

    for i, company in enumerate(companies):
        if not company.board_token:
            skipped_no_token += 1
            continue
        fetch = CONNECTORS[company.careers_api_type]
        raw_postings = fetch(company.board_token, company.name)
        for raw in raw_postings:
            existing = (
                db.query(Job)
                .filter(Job.source == raw.source, Job.source_id == raw.source_id)
                .first()
            )
            if existing:
                existing.title = raw.title
                existing.location = raw.location
                existing.jd_text = raw.jd_text
                existing.apply_url = raw.apply_url
                updated += 1
                job = existing
            else:
                job = Job(
                    source=raw.source,
                    source_id=raw.source_id,
                    url=raw.url,
                    title=raw.title,
                    company_id=company.id,
                    company_name=raw.company_name,
                    location=raw.location,
                    remote_flag=raw.remote_flag,
                    posted_at=raw.posted_at,
                    jd_text=raw.jd_text,
                    apply_url=raw.apply_url,
                    status="new",
                    warm_path=True,
                )
                db.add(job)
                created += 1

            score, breakdown, note = score_job(job, warm_path=True)
            job.score = score
            job.score_breakdown = breakdown
            job.analyst_note = note
            job.warm_path = True

        db.commit()
        if i < len(companies) - 1:
            time.sleep(settings.connector_poll_delay_seconds)

    return {
        "companies_checked": len(companies),
        "jobs_created": created,
        "jobs_updated": updated,
        "skipped_no_token": skipped_no_token,
    }
