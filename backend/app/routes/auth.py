from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import ChangePasswordIn, LoginIn, RegisterIn
from ..security import (
    COOKIE_SECURE,
    JWT_MINUTES,
    check_password,
    get_current_user,
    hash_password,
    make_token,
)
from ..utils import ok

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])


def user_dict(user):
    return {"id": user.id, "name": user.name, "email": user.email, "role": user.role}


@router.post("/register")
def register(data: RegisterIn, db: Session = Depends(get_db)):
    email = data.email.lower()
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(name=data.name, email=email, password_hash=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return ok(user_dict(user), "Account created", 201)


@router.post("/login")
def login(data: LoginIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email.lower()).first()
    if not user or not check_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Wrong email or password")

    res = ok(user_dict(user), "Logged in")
    res.set_cookie(
        "token",
        make_token(user),
        httponly=True,
        secure=COOKIE_SECURE,
        samesite="strict",
        max_age=JWT_MINUTES * 60,
    )
    return res


@router.post("/logout")
def logout():
    res = ok(message="Logged out")
    res.delete_cookie("token", httponly=True, secure=COOKIE_SECURE, samesite="strict")
    return res


@router.get("/me")
def me(user: User = Depends(get_current_user)):
    return ok(user_dict(user))


@router.put("/change-password")
def change_password(
    data: ChangePasswordIn,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not check_password(data.old_password, user.password_hash):
        raise HTTPException(status_code=400, detail="Old password is wrong")

    user.password_hash = hash_password(data.new_password)
    db.commit()
    return ok(message="Password changed")
