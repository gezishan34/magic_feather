from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from .. import result
from ..deps import get_db
from ..schemas import BatchDocumentDto, BatchOperDto, DocumentDto, DocumentQueryDto
from ..services import document_service

router = APIRouter()


@router.get("")
def get_document_by_id(id: int = Query(...), db: Session = Depends(get_db)):
    return result.ok(document_service.get_document_by_id(db, id))


@router.get("/page")
def get_page(current: int = Query(...), size: int = Query(...), db: Session = Depends(get_db)):
    return result.ok(document_service.query_page(db, current, size))


@router.post("/pageGeneral")
def get_page_general(
    current: int = Query(...),
    size: int = Query(...),
    dto: DocumentQueryDto = None,
    db: Session = Depends(get_db),
):
    if dto is None:
        dto = DocumentQueryDto()
    return result.ok(document_service.query_page_general(db, current, size, dto))


@router.post("/listByUser")
def list_by_user(dto: DocumentQueryDto, db: Session = Depends(get_db)):
    return result.ok(document_service.query_documents_by_user_id(db, dto))


@router.post("")
def add_document(dto: DocumentDto, db: Session = Depends(get_db)):
    return result.ok(document_service.add_document(db, dto))


@router.put("")
def update_by_id(dto: DocumentDto, db: Session = Depends(get_db)):
    document_service.update_document_by_id(db, dto)
    return result.ok()


@router.put("/byIds")
def update_by_ids(dto: BatchDocumentDto, db: Session = Depends(get_db)):
    document_service.update_document_by_ids(db, dto)
    return result.ok()


@router.put("/byUserId")
def update_by_user_id(
    dto: DocumentDto,
    userId: Optional[int] = Query(None, alias="userId"),
    db: Session = Depends(get_db),
):
    dto.name = None
    document_service.update_document_by_user_id(db, userId, dto)
    return result.ok()


@router.put("/recoverById")
def recover_by_id(id: int = Query(...), db: Session = Depends(get_db)):
    document_service.recover_document_by_id(db, id)
    return result.ok()


@router.delete("/byUserId")
def recycle_by_user_id(
    userId: Optional[int] = Query(None, alias="userId"),
    db: Session = Depends(get_db),
):
    document_service.recycle_document_by_user_id(db, userId)
    return result.ok()


@router.delete("/byIds")
def recycle_by_ids(dto: BatchOperDto, db: Session = Depends(get_db)):
    document_service.recycle_document_by_ids(db, dto.document_id_list)
    return result.ok()


@router.delete("/{id}")
def delete_by_id(id: int, db: Session = Depends(get_db)):
    document_service.delete_document_by_id(db, id)
    return result.ok()
