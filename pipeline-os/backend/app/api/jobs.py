from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.auth import require_token
from app.core.db import get_db
from app.models import Job
from app.schemas.schemas import JobOut, JobUpdate
from app.services.sync_service import sync_referral_companies

router = APIRouter(prefix="/api/jobs", tags=["jobs"], dependencies=[Depends(require_token)])


@router.get("", response_model=list[JobOut])
def list_jobs(
    status: str | None = None,
    warm_only: bool = False,
    db: Session = Depends(get_db),
):
    q = db.query(Job)
    if status:
        q = q.filter(Job.status == status)
    if warm_only:
        q = q.filter(Job.warm_path.is_(True))
    return q.order_by(desc(Job.score), desc(Job.created_at)).all()


@router.post("/sync")
def sync_jobs(db: Session = Depends(get_db)):
    """Manual trigger for the Greenhouse/Lever/Ashby sweep (7.2.2). Nightly
    auto-run is wired via APScheduler in main.py; this lets the owner force
    a sync from the dashboard without waiting."""
    return sync_referral_companies(db)


@router.get("/{job_id}", response_model=JobOut)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Not found")
    return job


@router.patch("/{job_id}", response_model=JobOut)
def update_job(job_id: int, payload: JobUpdate, db: Session = Depends(get_db)):
    job = db.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(job, field, value)
    db.commit()
    db.refresh(job)
    return job
