import logging

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import applications, companies, contacts, health, jobs, overview, referrals
from app.core.config import settings
from app.core.db import SessionLocal, init_db
from app.core.logging import setup_logging
from app.services.sync_service import sync_referral_companies

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title="Pipeline OS API", version="0.1.0")

# Localhost-only single-user tool; frontend dev server runs on :5173.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(companies.router)
app.include_router(contacts.router)
app.include_router(jobs.router)
app.include_router(applications.router)
app.include_router(referrals.router)
app.include_router(overview.router)

scheduler = BackgroundScheduler(timezone=settings.tz)


def _nightly_sync() -> None:
    db = SessionLocal()
    try:
        result = sync_referral_companies(db)
        logger.info("nightly connector sweep: %s", result)
    finally:
        db.close()


@app.on_event("startup")
def on_startup() -> None:
    init_db()
    scheduler.add_job(
        _nightly_sync,
        CronTrigger(hour=settings.sync_hour_local, minute=0),
        id="nightly_referral_sync",
        replace_existing=True,
    )
    scheduler.start()
    logger.info("Pipeline OS backend ready on %s:%s", settings.host, settings.port)


@app.on_event("shutdown")
def on_shutdown() -> None:
    scheduler.shutdown(wait=False)
