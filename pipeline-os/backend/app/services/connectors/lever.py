from __future__ import annotations

import datetime as dt
import logging

import httpx

from app.services.connectors.base import RawPosting

logger = logging.getLogger(__name__)


def fetch(board_token: str, company_name: str) -> list[RawPosting]:
    url = f"https://api.lever.co/v0/postings/{board_token}?mode=json"
    try:
        resp = httpx.get(url, timeout=15.0, headers={"User-Agent": "pipeline-os/0.1"})
        resp.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning("lever fetch failed for %s: %s", board_token, exc)
        return []

    postings: list[RawPosting] = []
    for job in resp.json():
        created_ms = job.get("createdAt")
        posted_at = (
            dt.datetime.fromtimestamp(created_ms / 1000, tz=dt.timezone.utc) if created_ms else None
        )
        categories = job.get("categories") or {}
        postings.append(
            RawPosting(
                source="lever",
                source_id=str(job["id"]),
                url=job.get("hostedUrl", ""),
                apply_url=job.get("applyUrl") or job.get("hostedUrl"),
                title=job.get("text", ""),
                company_name=company_name,
                location=categories.get("location"),
                remote_flag="remote" in (categories.get("location") or "").lower(),
                posted_at=posted_at,
                jd_text=job.get("descriptionPlain") or job.get("description"),
            )
        )
    return postings
