"""SQLAlchemy models. Table set per HANDOVER.md Section 14/7.1.

Kept intentionally simple for Phase 1: no embeddings/vector columns here
(ChromaDB is a Phase 2+ addition once the Generation/RAG service lands).
"""
from __future__ import annotations

import datetime as dt
import enum

from sqlalchemy import (
    JSON,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


def utcnow() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


class CareersApiType(str, enum.Enum):
    greenhouse = "greenhouse"
    lever = "lever"
    ashby = "ashby"
    custom = "custom"
    none = "none"


class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    referral_flag: Mapped[bool] = mapped_column(default=False)
    careers_api_type: Mapped[CareersApiType] = mapped_column(
        Enum(CareersApiType), default=CareersApiType.none
    )
    careers_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    board_token: Mapped[str | None] = mapped_column(
        String(255), nullable=True, doc="board slug/token used by the connector"
    )
    industry: Mapped[str | None] = mapped_column(String(255), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    contacts: Mapped[list["Contact"]] = relationship(back_populates="company")
    jobs: Mapped[list["Job"]] = relationship(back_populates="company")


class Contact(Base):
    __tablename__ = "contacts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    company_id: Mapped[int | None] = mapped_column(ForeignKey("companies.id"), nullable=True)
    name: Mapped[str] = mapped_column(String(255))
    role: Mapped[str | None] = mapped_column(String(255), nullable=True)
    relationship_type: Mapped[str | None] = mapped_column(
        String(100), nullable=True, doc="1st/2nd degree, alumni, former colleague, community, recruiter"
    )
    source: Mapped[str | None] = mapped_column(String(255), nullable=True)
    strength: Mapped[int] = mapped_column(Integer, default=3, doc="1-5 path strength")
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    last_touch: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    company: Mapped[Company | None] = relationship(back_populates="contacts")
    referrals: Mapped[list["Referral"]] = relationship(back_populates="contact")


class Job(Base):
    __tablename__ = "jobs"
    __table_args__ = (UniqueConstraint("source", "source_id", name="uq_job_source_source_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    source: Mapped[str] = mapped_column(String(50), index=True)
    source_id: Mapped[str] = mapped_column(String(255), index=True)
    url: Mapped[str] = mapped_column(String(1000))
    title: Mapped[str] = mapped_column(String(500))
    company_id: Mapped[int | None] = mapped_column(ForeignKey("companies.id"), nullable=True)
    company_name: Mapped[str] = mapped_column(String(255))
    location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    remote_flag: Mapped[bool] = mapped_column(default=False)
    salary_min: Mapped[float | None] = mapped_column(Float, nullable=True)
    salary_max: Mapped[float | None] = mapped_column(Float, nullable=True)
    currency: Mapped[str | None] = mapped_column(String(10), nullable=True)
    posted_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    jd_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    poster_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    apply_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    status: Mapped[str] = mapped_column(
        String(50), default="new", doc="new/filtered/suspect/queued/skipped/applied"
    )
    skip_reason: Mapped[str | None] = mapped_column(String(500), nullable=True)
    score: Mapped[float | None] = mapped_column(Float, nullable=True)
    score_breakdown: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    warm_path: Mapped[bool] = mapped_column(default=False)
    analyst_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    company: Mapped[Company | None] = relationship(back_populates="jobs")
    applications: Mapped[list["Application"]] = relationship(back_populates="job")
    referrals: Mapped[list["Referral"]] = relationship(back_populates="job")


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    job_id: Mapped[int | None] = mapped_column(ForeignKey("jobs.id"), nullable=True)
    company_name: Mapped[str] = mapped_column(String(255))
    role_title: Mapped[str] = mapped_column(String(500))
    channel: Mapped[str] = mapped_column(
        String(50), default="cold_apply", doc="cold_apply/referral/warm_intro"
    )
    primary_contact_id: Mapped[int | None] = mapped_column(ForeignKey("contacts.id"), nullable=True)
    status: Mapped[str] = mapped_column(
        String(50), default="applied", doc="applied/viewed/replied/interview/offer/rejected"
    )
    applied_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    job: Mapped[Job | None] = relationship(back_populates="applications")
    primary_contact: Mapped[Contact | None] = relationship()
    events: Mapped[list["ApplicationEvent"]] = relationship(
        back_populates="application", order_by="ApplicationEvent.event_at"
    )


class ApplicationEvent(Base):
    """Append-only activity log. This is the analytics substrate (HANDOVER 2.2/15)."""

    __tablename__ = "application_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    application_id: Mapped[int] = mapped_column(ForeignKey("applications.id"), index=True)
    event_type: Mapped[str] = mapped_column(
        String(50),
        doc=(
            "applied/viewed/interview_round/thank_you_sent/referral_ask_sent/"
            "followup_sent/response/rejected/offer/ctc_discussion/silent_flagged"
        ),
    )
    event_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    contact_id: Mapped[int | None] = mapped_column(ForeignKey("contacts.id"), nullable=True)
    cc_contact_id: Mapped[int | None] = mapped_column(ForeignKey("contacts.id"), nullable=True)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    application: Mapped[Application] = relationship(back_populates="events")
    contact: Mapped[Contact | None] = relationship(foreign_keys=[contact_id])
    cc_contact: Mapped[Contact | None] = relationship(foreign_keys=[cc_contact_id])


class Referral(Base):
    __tablename__ = "referrals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    contact_id: Mapped[int] = mapped_column(ForeignKey("contacts.id"))
    company_id: Mapped[int | None] = mapped_column(ForeignKey("companies.id"), nullable=True)
    job_id: Mapped[int | None] = mapped_column(ForeignKey("jobs.id"), nullable=True)
    status: Mapped[str] = mapped_column(
        String(50),
        default="identified",
        doc="identified/asked/intro_made/applied_with_referral/response",
    )
    ask_type: Mapped[str | None] = mapped_column(
        String(50), nullable=True, doc="direct_referral/intro_request/informational_chat"
    )
    asked_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    response_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    contact: Mapped[Contact] = relationship(back_populates="referrals")
    company: Mapped[Company | None] = relationship()
    job: Mapped[Job | None] = relationship(back_populates="referrals")


class Setting(Base):
    """Key/value ground-truth + config store. Guardrails are data, not code (CLAUDE.md)."""

    __tablename__ = "settings"

    key: Mapped[str] = mapped_column(String(255), primary_key=True)
    value: Mapped[dict] = mapped_column(JSON)
    updated_at: Mapped[dt.datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)
