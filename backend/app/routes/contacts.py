from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Contact, User
from ..schemas import ContactIn
from ..security import decrypt, encrypt, get_current_user
from ..utils import ok

router = APIRouter(prefix="/api/v1/contacts", tags=["contacts"])


def contact_dict(c):
    return {
        "id": c.id,
        "name": c.name,
        "email": c.email,
        "phone": decrypt(c.phone_encrypted),
        "city": c.city,
        "notes": c.notes,
        "created_at": c.created_at,
    }


def find_contact(db, contact_id, user):
    c = db.query(Contact).filter(Contact.id == contact_id, Contact.owner_id == user.id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Contact not found")
    return c


@router.get("")
def list_contacts(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.query(Contact).filter(Contact.owner_id == user.id).order_by(Contact.name).all()
    return ok([contact_dict(c) for c in rows])


@router.post("")
def add_contact(data: ContactIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    c = Contact(
        owner_id=user.id,
        name=data.name,
        email=data.email,
        phone_encrypted=encrypt(data.phone),
        city=data.city,
        notes=data.notes,
    )
    db.add(c)
    db.commit()
    db.refresh(c)
    return ok(contact_dict(c), "Contact added", 201)


@router.get("/{contact_id}")
def get_contact(contact_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return ok(contact_dict(find_contact(db, contact_id, user)))


@router.put("/{contact_id}")
def update_contact(
    contact_id: int,
    data: ContactIn,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    c = find_contact(db, contact_id, user)
    c.name = data.name
    c.email = data.email
    c.phone_encrypted = encrypt(data.phone)
    c.city = data.city
    c.notes = data.notes
    db.commit()
    db.refresh(c)
    return ok(contact_dict(c), "Contact updated")


@router.delete("/{contact_id}")
def delete_contact(contact_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    c = find_contact(db, contact_id, user)
    db.delete(c)
    db.commit()
    return ok(message="Contact deleted")
