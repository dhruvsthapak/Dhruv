import datetime as dt

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import require_token
from app.core.db import get_db
from app.models import Application, ApplicationEvent
from app.schemas.schemas import ApplicationEventIn, ApplicationEventOut, ApplicationIn, ApplicationOut
from app.services.cadence import compute_cadence

router = APIRouter(prefix="/api/applications", tags=["applications"], dependencies=[Depends(require_token)])


def _to_out(app: Application) -> ApplicationOut:
    cadence = compute_cadence(
        status=app.status,
        applied_at=app.applied_at,
        channel=app.channel,
        events=app.events,
    )
    out = ApplicationOut.model_validate(app)
    out.next_action = cadence.next_action
    out.next_action_due = cadence.next_action_due
    out.overdue = cadence.overdue
    out.days_since_last_event = cadence.days_since_last_event
    return out


@router.get("", response_model=list[ApplicationOut])
def list_applications(overdue_only: bool = False, db: Session = Depends(get_db)):
    apps = db.query(Application).all()
    out = [_to_out(a) for a in apps]
    if overdue_only:
        out = [a for a in out if a.overdue]
    return sorted(out, key=lambda a: (not a.overdue, a.next_action_due or dt.datetime.max.replace(tzinfo=dt.timezone.utc)))


@router.post("", response_model=ApplicationOut)
def create_application(payload: ApplicationIn, db: Session = Depends(get_db)):
    data = payload.model_dump()
    if data.get("applied_at") is None:
        data["applied_at"] = dt.datetime.now(dt.timezone.utc)
    application = Application(**data)
    db.add(application)
    db.commit()
    db.refresh(application)
    return _to_out(application)


@router.get("/{application_id}", response_model=ApplicationOut)
def get_application(application_id: int, db: Session = Depends(get_db)):
    application = db.get(Application, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Not found")
    return _to_out(application)


@router.post("/{application_id}/events", response_model=ApplicationEventOut)
def add_event(application_id: int, payload: ApplicationEventIn, db: Session = Depends(get_db)):
    application = db.get(Application, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Not found")
    data = payload.model_dump()
    if data.get("event_at") is None:
        data["event_at"] = dt.datetime.now(dt.timezone.utc)
    event = ApplicationEvent(application_id=application_id, **data)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event
