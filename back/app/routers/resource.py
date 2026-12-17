from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from .. import result
from ..deps import get_db
from ..schemas import BatchOperDto
from ..services import resource_service

router = APIRouter()


@router.get("/byUser")
def get_resource_by_user_id(
    userId: Optional[int] = Query(None, alias="userId"),
    isRecycle: Optional[bool] = Query(None, alias="isRecycle"),
    db: Session = Depends(get_db),
):
    return result.ok(resource_service.get_by_user_id(db, userId, isRecycle))


@router.put("/recoverByUserId")
def recover_by_user_id(id: Optional[int] = Query(None), db: Session = Depends(get_db)):
    return result.ok(resource_service.recover_by_user_id(db, id))


@router.put("/recoverByIds")
def recover_by_ids(dto: BatchOperDto, db: Session = Depends(get_db)):
    return result.ok(resource_service.recover_by_ids(db, dto))


@router.delete("/deleteEntireByUserId")
def delete_entire_by_user_id(id: Optional[int] = Query(None), db: Session = Depends(get_db)):
    return result.ok(resource_service.delete_entire_by_user_id(db, id))


@router.delete("/deleteEntireByIds")
def delete_entire_by_ids(dto: BatchOperDto, db: Session = Depends(get_db)):
    return result.ok(resource_service.delete_entire_by_ids(db, dto))
