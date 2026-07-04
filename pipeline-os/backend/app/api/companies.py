from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import require_token
from app.core.db import get_db
from app.models import Company
from app.schemas.schemas import CompanyIn, CompanyOut

router = APIRouter(prefix="/api/companies", tags=["companies"], dependencies=[Depends(require_token)])


@router.get("", response_model=list[CompanyOut])
def list_companies(referral_only: bool = False, db: Session = Depends(get_db)):
    q = db.query(Company)
    if referral_only:
        q = q.filter(Company.referral_flag.is_(True))
    return q.order_by(Company.name).all()


@router.post("", response_model=CompanyOut)
def create_company(payload: CompanyIn, db: Session = Depends(get_db)):
    existing = db.query(Company).filter(Company.name == payload.name).first()
    if existing:
        raise HTTPException(status_code=409, detail="Company already exists")
    company = Company(**payload.model_dump())
    db.add(company)
    db.commit()
    db.refresh(company)
    return company


@router.get("/{company_id}", response_model=CompanyOut)
def get_company(company_id: int, db: Session = Depends(get_db)):
    company = db.get(Company, company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Not found")
    return company
