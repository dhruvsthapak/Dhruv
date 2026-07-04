from __future__ import annotations

import datetime as dt

from pydantic import BaseModel, ConfigDict


class CompanyIn(BaseModel):
    name: str
    referral_flag: bool = False
    careers_api_type: str = "none"
    careers_url: str | None = None
    board_token: str | None = None
    industry: str | None = None
    notes: str | None = None


class CompanyOut(CompanyIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: dt.datetime


class ContactIn(BaseModel):
    company_id: int | None = None
    name: str
    role: str | None = None
    relationship_type: str | None = None
    source: str | None = None
    strength: int = 3
    email: str | None = None
    last_touch: dt.datetime | None = None
    notes: str | None = None


class ContactOut(ContactIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: dt.datetime


class JobOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    source: str
    source_id: str
    url: str
    title: str
    company_id: int | None
    company_name: str
    location: str | None
    remote_flag: bool
    salary_min: float | None
    salary_max: float | None
    currency: str | None
    posted_at: dt.datetime | None
    jd_text: str | None
    poster_name: str | None
    apply_url: str | None
    status: str
    skip_reason: str | None
    score: float | None
    score_breakdown: dict | None
    warm_path: bool
    analyst_note: str | None
    created_at: dt.datetime


class JobUpdate(BaseModel):
    status: str | None = None
    skip_reason: str | None = None


class ApplicationEventIn(BaseModel):
    event_type: str
    event_at: dt.datetime | None = None
    note: str | None = None
    contact_id: int | None = None
    cc_contact_id: int | None = None


class ApplicationEventOut(ApplicationEventIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    application_id: int
    event_at: dt.datetime
    created_at: dt.datetime


class ApplicationIn(BaseModel):
    job_id: int | None = None
    company_name: str
    role_title: str
    channel: str = "cold_apply"
    primary_contact_id: int | None = None
    status: str = "applied"
    applied_at: dt.datetime | None = None
    notes: str | None = None


class ApplicationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    job_id: int | None
    company_name: str
    role_title: str
    channel: str
    primary_contact_id: int | None
    status: str
    applied_at: dt.datetime
    notes: str | None
    created_at: dt.datetime
    events: list[ApplicationEventOut] = []
    next_action: str | None = None
    next_action_due: dt.datetime | None = None
    overdue: bool = False
    days_since_last_event: int | None = None


class ReferralIn(BaseModel):
    contact_id: int
    company_id: int | None = None
    job_id: int | None = None
    status: str = "identified"
    ask_type: str | None = None
    asked_at: dt.datetime | None = None
    response_at: dt.datetime | None = None
    notes: str | None = None


class ReferralOut(ReferralIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: dt.datetime
    overdue: bool = False


class OverviewOut(BaseModel):
    callbacks_this_week: int
    referral_asks_this_week: int
    interviews_this_week: int
    overdue_actions: int
    queue_depth: int
    active_applications: int
    active_referrals: int
    silent_flags: int
