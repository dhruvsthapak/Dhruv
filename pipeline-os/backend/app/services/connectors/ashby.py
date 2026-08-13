from __future__ import annotations

import datetime as dt
import logging

import httpx

from app.services.connectors.base import RawPosting

logger = logging.getLogger(__name__)


def fetch(board_token: str, company_name: str) -> list[RawPosting]:
    url = f"https://api.ashbyhq.com/posting-api/job-board/{board_token}"
    try:
        resp = httpx.get(url, timeout=15.0, headers={"User-Agent": "pipeline-os/0.1"})
        resp.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning("ashby fetch failed for %s: %s", board_token, exc)
        return []

    postings: list[RawPosting] = []
    for job in resp.json().get("jobs", []):
        published = job.get("publishedAt")
        posted_at = None
        if published:
            try:
                posted_at = dt.datetime.fromisoformat(published.replace("Z", "+00:00"))
            except ValueError:
                posted_at = None
        postings.append(
            RawPosting(
                source="ashby",
                source_id=str(job.get("id")),
                url=job.get("jobUrl", ""),
                apply_url=job.get("applyUrl") or job.get("jobUrl"),
                title=job.get("title", ""),
                company_name=company_name,
                location=job.get("location"),
                remote_flag=bool(job.get("isRemote")),
                posted_at=posted_at,
                jd_text=job.get("descriptionPlain"),
            )
        )
    return postings
