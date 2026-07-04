import datetime as dt

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import require_token
from app.core.db import get_db
from app.models import Application, ApplicationEvent, Job, Referral
from app.schemas.schemas import OverviewOut
from app.services.cadence import compute_cadence

router = APIRouter(prefix="/api/overview", tags=["overview"], dependencies=[Depends(require_token)])

CALLBACK_EVENTS = {"response", "viewed", "interview_round", "offer"}


@router.get("", response_model=OverviewOut)
def overview(db: Session = Depends(get_db)):
    now = dt.datetime.now(dt.timezone.utc)
    week_ago = now - dt.timedelta(days=7)

    events = db.query(ApplicationEvent).filter(ApplicationEvent.event_at >= week_ago).all()
    callbacks_this_week = sum(1 for e in events if e.event_type in CALLBACK_EVENTS)
    interviews_this_week = sum(1 for e in events if e.event_type == "interview_round")

    referral_asks_this_week = (
        db.query(Referral).filter(Referral.asked_at.isnot(None), Referral.asked_at >= week_ago).count()
    )

    applications = db.query(Application).all()
    overdue_actions = 0
    silent_flags = 0
    active_applications = 0
    for a in applications:
        if a.status not in ("rejected", "offer"):
            active_applications += 1
        cadence = compute_cadence(status=a.status, applied_at=a.applied_at, channel=a.channel, events=a.events)
        if cadence.overdue:
            overdue_actions += 1
        if cadence.next_action and "Silent" in cadence.next_action:
            silent_flags += 1

    referrals = db.query(Referral).all()
    active_referrals = 0
    for r in referrals:
        if r.status != "response":
            active_referrals += 1
        if r.status == "asked" and r.asked_at and not r.response_at:
            asked_at = r.asked_at if r.asked_at.tzinfo else r.asked_at.replace(tzinfo=dt.timezone.utc)
            if (now - asked_at).days > 3:
                overdue_actions += 1

    queue_depth = db.query(Job).filter(Job.status.in_(["new", "queued"])).count()

    return OverviewOut(
        callbacks_this_week=callbacks_this_week,
        referral_asks_this_week=referral_asks_this_week,
        interviews_this_week=interviews_this_week,
        overdue_actions=overdue_actions,
        queue_depth=queue_depth,
        active_applications=active_applications,
        active_referrals=active_referrals,
        silent_flags=silent_flags,
    )
