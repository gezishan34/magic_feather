from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from .. import result
from ..deps import get_db
from ..schemas import DirectoryDto
from ..services import directory_service

router = APIRouter()


@router.get("")
def get_directory_by_id(id: int = Query(...), db: Session = Depends(get_db)):
    return result.ok(directory_service.get_directory_by_id(db, id))


@router.post("")
def add_directory(dto: DirectoryDto, db: Session = Depends(get_db)):
    directory_service.add_directory(db, dto)
    return result.ok()


@router.put("")
def update_directory(dto: DirectoryDto, db: Session = Depends(get_db)):
    directory_service.update_directory_by_id(db, dto)
    return result.ok()


@router.put("/recoverById")
def recover_by_id(id: int = Query(...), db: Session = Depends(get_db)):
    directory_service.recover_directory_by_id(db, id)
    return result.ok()


@router.delete("/{id}")
def delete_directory_by_id(id: int, db: Session = Depends(get_db)):
    directory_service.delete_directory_by_id(db, id)
    return result.ok()
