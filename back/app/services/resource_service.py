from sqlalchemy import delete, update

from ..context import get_user_id
from ..models import Directory, Document
from ..vo import directory_vo, document_vo


def get_by_user_id(db, user_id, is_recycle):
    if user_id is None:
        user_id = get_user_id()
    if is_recycle is None:
        is_recycle = False

    docs = (
        db.query(Document)
        .filter(Document.user_id == user_id, Document.is_recycle == is_recycle)
        .order_by(Document.directory_id.asc())
        .all()
    )
    dirs = (
        db.query(Directory)
        .filter(Directory.user_id == user_id, Directory.is_recycle == is_recycle)
        .order_by(Directory.directory_id)
        .all()
    )

    dir_map = {d.directory_id: d for d in dirs}
    documents_list = []
    document_list = []

    for i, doc in enumerate(docs):
        key = doc.directory_id
        if key is None or key not in dir_map:
            document_list.append(document_vo(doc))
        else:
            if i == 0 or docs[i - 1].directory_id != doc.directory_id:
                directory = dir_map[key]
                dir_map[key] = None
                documents_list.append(
                    {"document_list": [], "directory": directory_vo(directory)}
                )
            documents_list[-1]["document_list"].append(document_vo(doc))

    for directory in dir_map.values():
        if directory is not None:
            documents_list.append(
                {"document_list": [], "directory": directory_vo(directory)}
            )

    return {
        "documents_list": documents_list,
        "document_list": document_list,
        "size": len(docs),
    }


def recover_by_ids(db, dto):
    cnt = 0
    if dto.document_id_list:
        res = db.execute(
            update(Document)
            .where(Document.document_id.in_(dto.document_id_list))
            .values(is_recycle=False)
        )
        cnt += res.rowcount

    if dto.directory_id_list:
        res = db.execute(
            update(Directory)
            .where(Directory.directory_id.in_(dto.directory_id_list))
            .values(is_recycle=False)
        )
        cnt += res.rowcount
        res = db.execute(
            update(Document)
            .where(Document.directory_id.in_(dto.directory_id_list))
            .values(is_recycle=False)
        )
        cnt += res.rowcount

    db.commit()
    return cnt


def delete_entire_by_ids(db, dto):
    cnt = 0
    if dto.document_id_list:
        res = db.execute(
            delete(Document).where(
                Document.document_id.in_(dto.document_id_list),
                Document.is_recycle == True,
            )
        )
        cnt += res.rowcount

    if dto.directory_id_list:
        res = db.execute(
            delete(Directory).where(
                Directory.directory_id.in_(dto.directory_id_list),
                Directory.is_recycle == True,
            )
        )
        cnt += res.rowcount
        res = db.execute(
            delete(Document).where(Document.directory_id.in_(dto.directory_id_list))
        )
        cnt += res.rowcount

    db.commit()
    return cnt


def recover_by_user_id(db, user_id):
    if user_id is None:
        user_id = get_user_id()

    cnt = 0
    res = db.execute(
        update(Document)
        .where(Document.is_recycle == True, Document.user_id == user_id)
        .values(is_recycle=False)
    )
    cnt += res.rowcount
    res = db.execute(
        update(Directory)
        .where(Directory.is_recycle == True, Directory.user_id == user_id)
        .values(is_recycle=False)
    )
    cnt += res.rowcount
    db.commit()
    return cnt


def delete_entire_by_user_id(db, user_id):
    if user_id is None:
        user_id = get_user_id()

    cnt = 0
    res = db.execute(
        delete(Document).where(
            Document.user_id == user_id, Document.is_recycle == True
        )
    )
    cnt += res.rowcount
    res = db.execute(
        delete(Directory).where(
            Directory.user_id == user_id, Directory.is_recycle == True
        )
    )
    cnt += res.rowcount
    db.commit()
    return cnt
