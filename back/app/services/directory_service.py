from datetime import datetime

from sqlalchemy import delete, update

from ..constants import ExceptionCell
from ..context import get_user_id
from ..exceptions import biz_error
from ..models import Directory, Document
from ..vo import directory_vo


def _active_directories(db, user_id):
    return (
        db.query(Directory)
        .filter(Directory.user_id == user_id, Directory.is_recycle == False)
        .all()
    )


def get_directory_by_id(db, directory_id):
    directory = db.get(Directory, directory_id)
    if directory is None or directory.is_recycle:
        raise biz_error(ExceptionCell.GET_NOT_FOUND)
    return directory_vo(directory)


def add_directory(db, dto):
    user_id = dto.user_id if dto.user_id is not None else get_user_id()
    name = dto.name

    for item in _active_directories(db, user_id):
        if item.name == name:
            raise biz_error(ExceptionCell.REPETITION, f"您已存在名为【{name}】的目录")

    now = datetime.now()
    directory = Directory(
        user_id=user_id,
        name=name,
        is_recycle=False,
        create_date=now,
        update_date=now,
    )
    db.add(directory)
    db.commit()


def update_directory_by_id(db, dto):
    directory_id = dto.directory_id
    if directory_id is None:
        raise biz_error(ExceptionCell.UPDATE_NOT_FOUND, f"找不到id为【{directory_id}】的目录")

    user_id = dto.user_id if dto.user_id is not None else get_user_id()
    name = dto.name

    if name is not None:
        q = db.query(Directory).filter(
            Directory.user_id == user_id, Directory.is_recycle == False
        )
        q = q.filter(Directory.directory_id != directory_id)
        for item in q.all():
            if item.name == name:
                raise biz_error(ExceptionCell.REPETITION, f"您已存在名为【{name}】的目录")

    directory = db.get(Directory, directory_id)
    if directory is None:
        raise biz_error(ExceptionCell.UPDATE_NOT_FOUND, f"找不到id为【{directory_id}】的目录")

    if name is not None:
        directory.name = name
    directory.update_date = datetime.now()
    db.commit()


def recover_directory_by_id(db, directory_id):
    directory = db.get(Directory, directory_id)
    if directory is None:
        raise biz_error(ExceptionCell.UPDATE_NOT_FOUND, f"找不到id为【{directory_id}】的目录")

    directory.is_recycle = False
    db.execute(
        update(Document)
        .where(Document.directory_id == directory_id)
        .values(is_recycle=False)
    )
    db.commit()


def delete_directory_by_id(db, directory_id):
    directory = db.get(Directory, directory_id)
    if directory is None:
        raise biz_error(ExceptionCell.DELETE_NOT_FOUND)

    if directory.is_recycle:
        db.execute(delete(Document).where(Document.directory_id == directory_id))
        db.delete(directory)
    else:
        directory.is_recycle = True
        directory.update_date = datetime.now()
        db.execute(
            update(Document)
            .where(Document.directory_id == directory_id)
            .values(is_recycle=True, update_date=datetime.now())
        )
    db.commit()
