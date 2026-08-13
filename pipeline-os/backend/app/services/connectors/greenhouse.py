from __future__ import annotations

import datetime as dt
import logging

import httpx

from app.services.connectors.base import RawPosting

logger = logging.getLogger(__name__)


def fetch(board_token: str, company_name: str) -> list[RawPosting]:
    url = f"https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs?content=true"
    try:
        resp = httpx.get(url, timeout=15.0, headers={"User-Agent": "pipeline-os/0.1"})
        resp.raise_for_status()
    except httpx.HTTPError as exc:
        logger.warning("greenhouse fetch failed for %s: %s", board_token, exc)
        return []

    postings: list[RawPosting] = []
    for job in resp.json().get("jobs", []):
        updated = job.get("updated_at")
        posted_at = None
        if updated:
            try:
                posted_at = dt.datetime.fromisoformat(updated.replace("Z", "+00:00"))
            except ValueError:
                posted_at = None
        postings.append(
            RawPosting(
                source="greenhouse",
                source_id=str(job["id"]),
                url=job.get("absolute_url", ""),
                apply_url=job.get("absolute_url"),
                title=job.get("title", ""),
                company_name=company_name,
                location=(job.get("location") or {}).get("name"),
                posted_at=posted_at,
                jd_text=job.get("content"),
            )
        )
    return postings
