import datetime as dt

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import require_token
from app.core.db import get_db
from app.models import Referral
from app.schemas.schemas import ReferralIn, ReferralOut

router = APIRouter(prefix="/api/referrals", tags=["referrals"], dependencies=[Depends(require_token)])


def _to_out(ref: Referral) -> ReferralOut:
    out = ReferralOut.model_validate(ref)
    if ref.status == "asked" and ref.asked_at and not ref.response_at:
        asked_at = ref.asked_at if ref.asked_at.tzinfo else ref.asked_at.replace(tzinfo=dt.timezone.utc)
        out.overdue = (dt.datetime.now(dt.timezone.utc) - asked_at).days > 3
    return out


@router.get("", response_model=list[ReferralOut])
def list_referrals(status: str | None = None, db: Session = Depends(get_db)):
    q = db.query(Referral)
    if status:
        q = q.filter(Referral.status == status)
    return [_to_out(r) for r in q.all()]


@router.post("", response_model=ReferralOut)
def create_referral(payload: ReferralIn, db: Session = Depends(get_db)):
    referral = Referral(**payload.model_dump())
    db.add(referral)
    db.commit()
    db.refresh(referral)
    return _to_out(referral)


@router.get("/{referral_id}", response_model=ReferralOut)
def get_referral(referral_id: int, db: Session = Depends(get_db)):
    referral = db.get(Referral, referral_id)
    if not referral:
        raise HTTPException(status_code=404, detail="Not found")
    return _to_out(referral)


@router.patch("/{referral_id}", response_model=ReferralOut)
def update_referral(referral_id: int, payload: ReferralIn, db: Session = Depends(get_db)):
    referral = db.get(Referral, referral_id)
    if not referral:
        raise HTTPException(status_code=404, detail="Not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(referral, field, value)
    db.commit()
    db.refresh(referral)
    return _to_out(referral)
