from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import require_token
from app.core.db import get_db
from app.models import Contact
from app.schemas.schemas import ContactIn, ContactOut

router = APIRouter(prefix="/api/contacts", tags=["contacts"], dependencies=[Depends(require_token)])


@router.get("", response_model=list[ContactOut])
def list_contacts(company_id: int | None = None, db: Session = Depends(get_db)):
    q = db.query(Contact)
    if company_id is not None:
        q = q.filter(Contact.company_id == company_id)
    return q.order_by(Contact.name).all()


@router.post("", response_model=ContactOut)
def create_contact(payload: ContactIn, db: Session = Depends(get_db)):
    contact = Contact(**payload.model_dump())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


@router.get("/{contact_id}", response_model=ContactOut)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = db.get(Contact, contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Not found")
    return contact
