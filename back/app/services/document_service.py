from datetime import datetime

from sqlalchemy import update

from ..constants import ExceptionCell
from ..context import get_user_id
from ..exceptions import biz_error
from ..models import Document
from ..vo import document_vo, page_result


def _active_documents(db, user_id):
    return (
        db.query(Document)
        .filter(Document.user_id == user_id, Document.is_recycle == False)
        .all()
    )


def get_document_by_id(db, document_id):
    document = db.get(Document, document_id)
    if document is None or document.is_recycle:
        raise biz_error(ExceptionCell.GET_NOT_FOUND)
    return document_vo(document)


def add_document(db, dto):
    user_id = get_user_id()
    name = dto.name
    if name is None:
        name = datetime.now().isoformat(timespec="milliseconds")

    for item in _active_documents(db, user_id):
        if item.name == name:
            raise biz_error(ExceptionCell.REPETITION, f"您已存在名为【{name}】的文档")

    size = None
    if dto.data is not None:
        size = len(dto.data.encode("utf-8"))

    now = datetime.now()
    document = Document(
        user_id=user_id,
        directory_id=dto.directory_id,
        data=dto.data,
        name=name,
        size=size,
        label=dto.label,
        is_cooperation=dto.is_cooperation if dto.is_cooperation is not None else False,
        is_collection=dto.is_collection if dto.is_collection is not None else False,
        is_recycle=False,
        create_date=now,
        update_date=now,
    )
    db.add(document)
    db.flush()
    document_id = document.document_id
    db.commit()
    return document_id


def query_page(db, current, size):
    q = db.query(Document).filter(Document.is_recycle == False)
    total = q.count()
    docs = (
        q.order_by(Document.user_id, Document.directory_id)
        .offset((current - 1) * size)
        .limit(size)
        .all()
    )
    return page_result([document_vo(d) for d in docs], total, current, size)


def query_page_general(db, current, size, dto):
    q = db.query(Document).filter(Document.is_recycle == False)
    if dto.user_id is not None:
        q = q.filter(Document.user_id == dto.user_id)
    if dto.directory_id is not None:
        q = q.filter(Document.directory_id == dto.directory_id)
    total = q.count()
    docs = (
        q.order_by(Document.document_id)
        .offset((current - 1) * size)
        .limit(size)
        .all()
    )
    return page_result([document_vo(d) for d in docs], total, current, size)


def query_documents_by_user_id(db, dto):
    user_id = dto.user_id if dto.user_id is not None else get_user_id()
    q = db.query(Document).filter(Document.is_recycle == False)
    if user_id is not None:
        q = q.filter(Document.user_id == user_id)
    if dto.directory_id is not None:
        q = q.filter(Document.directory_id == dto.directory_id)
    docs = q.order_by(Document.directory_id.asc()).all()
    return [document_vo(d) for d in docs]


def recover_document_by_id(db, document_id):
    document = db.get(Document, document_id)
    if document is None:
        raise biz_error(ExceptionCell.UPDATE_NOT_FOUND, f"找不到id为【{document_id}】的文档")
    document.is_recycle = False
    db.commit()


def update_document_by_user_id(db, user_id, dto):
    if user_id is None:
        user_id = get_user_id()

    values = {}
    if dto.directory_id is not None:
        values["directory_id"] = dto.directory_id
    if dto.data is not None:
        values["data"] = dto.data
    if dto.label is not None:
        values["label"] = dto.label
    if dto.is_cooperation is not None:
        values["is_cooperation"] = dto.is_cooperation
    if dto.is_collection is not None:
        values["is_collection"] = dto.is_collection

    if values:
        db.execute(
            update(Document).where(Document.user_id == user_id).values(**values)
        )
        db.commit()


def update_document_by_ids(db, dto):
    ids = dto.document_id_list
    if not ids:
        return

    values = {}
    if dto.directory_id is not None:
        values["directory_id"] = dto.directory_id
    if dto.data is not None:
        values["data"] = dto.data
    if dto.name is not None:
        values["name"] = dto.name
    if dto.label is not None:
        values["label"] = dto.label
    if dto.is_cooperation is not None:
        values["is_cooperation"] = dto.is_cooperation
    if dto.is_collection is not None:
        values["is_collection"] = dto.is_collection

    if values:
        db.execute(
            update(Document).where(Document.document_id.in_(ids)).values(**values)
        )
        db.commit()


def recycle_document_by_user_id(db, user_id):
    if user_id is None:
        user_id = get_user_id()
    db.execute(
        update(Document)
        .where(Document.user_id == user_id, Document.is_recycle == False)
        .values(is_recycle=True)
    )
    db.commit()


def recycle_document_by_ids(db, ids):
    if not ids:
        return
    db.execute(
        update(Document)
        .where(Document.document_id.in_(ids), Document.is_recycle == False)
        .values(is_recycle=True)
    )
    db.commit()


def update_document_by_id(db, dto):
    document_id = dto.document_id
    document = db.get(Document, document_id)
    if document is None:
        raise biz_error(ExceptionCell.UPDATE_NOT_FOUND, f"找不到id为【{document_id}】的文档")

    if dto.name is not None:
        user_id = get_user_id()
        for item in _active_documents(db, user_id):
            if item.document_id != document_id and item.name == dto.name:
                raise biz_error(ExceptionCell.REPETITION, f"您已存在名为【{dto.name}】的文档")

    if dto.directory_id is not None:
        document.directory_id = dto.directory_id
    if dto.name is not None:
        document.name = dto.name
    if dto.label is not None:
        document.label = dto.label
    if dto.is_cooperation is not None:
        document.is_cooperation = dto.is_cooperation
    if dto.is_collection is not None:
        document.is_collection = dto.is_collection
    if dto.data is not None:
        document.data = dto.data
        document.size = len(dto.data.encode("utf-8"))
        document.update_date = datetime.now()

    db.commit()


def delete_document_by_id(db, document_id):
    document = db.get(Document, document_id)
    if document is None:
        raise biz_error(ExceptionCell.DELETE_NOT_FOUND)

    if document.is_recycle:
        db.delete(document)
    else:
        document.is_recycle = True
        document.update_date = datetime.now()
    db.commit()
