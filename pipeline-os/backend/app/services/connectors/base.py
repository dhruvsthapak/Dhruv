from __future__ import annotations

import dataclasses
import datetime as dt


@dataclasses.dataclass
class RawPosting:
    source: str
    source_id: str
    url: str
    title: str
    company_name: str
    location: str | None = None
    remote_flag: bool = False
    posted_at: dt.datetime | None = None
    jd_text: str | None = None
    apply_url: str | None = None
    salary_min: float | None = None
    salary_max: float | None = None
    currency: str | None = None
