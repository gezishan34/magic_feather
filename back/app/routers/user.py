from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from .. import result
from ..deps import get_db
from ..schemas import UserDto, UserLoginDto
from ..services import user_service

router = APIRouter()


@router.get("/byId")
def get_by_id(id: Optional[int] = Query(None), db: Session = Depends(get_db)):
    return result.ok(user_service.get_user_by_id(db, id))


@router.get("")
def get_by_account(account: Optional[str] = Query(None), db: Session = Depends(get_db)):
    return result.ok(user_service.get_user_by_account(db, account))


@router.get("/page")
def get_page(current: int = Query(...), size: int = Query(...), db: Session = Depends(get_db)):
    return result.ok(user_service.query_page(db, current, size))


@router.post("/register")
def register(dto: UserDto, db: Session = Depends(get_db)):
    user_service.add_user(db, dto)
    return result.ok()


@router.post("/login")
def login(dto: UserLoginDto, db: Session = Depends(get_db)):
    return result.ok(user_service.login(db, dto))


@router.post("/loginByEmailCode")
def login_by_email_code(dto: UserLoginDto, db: Session = Depends(get_db)):
    return result.ok(user_service.login_by_email_code(db, dto))


@router.put("")
def update(dto: UserDto, db: Session = Depends(get_db)):
    user_service.update_user_by_id(db, dto)
    return result.ok()


@router.put("/updatePassword")
def update_password(dto: UserLoginDto, db: Session = Depends(get_db)):
    user_service.update_password(db, dto)
    return result.ok()


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    user_service.delete_user_by_id(db, id)
    return result.ok()
