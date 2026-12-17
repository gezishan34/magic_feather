def _iso(dt):
    if dt is None:
        return None
    return dt.isoformat(timespec="milliseconds")


def user_vo(u):
    return {
        "user_id": u.user_id,
        "account": u.account,
        "name": u.name,
        "gender": u.gender,
        "user_rank": u.user_rank,
        "phone": u.phone,
        "email": u.email,
        "info": u.info,
        "avatar": u.avatar,
        "point": u.point,
        "create_date": _iso(u.create_date),
        "update_date": _iso(u.update_date),
    }


def directory_vo(d):
    return {
        "directory_id": d.directory_id,
        "name": d.name,
        "create_date": _iso(d.create_date),
        "update_date": _iso(d.update_date),
    }


def document_vo(d):
    return {
        "document_id": d.document_id,
        "directory_id": d.directory_id,
        "data": d.data,
        "name": d.name,
        "size": d.size,
        "label": d.label,
        "is_cooperation": d.is_cooperation,
        "is_collection": d.is_collection,
        "create_date": _iso(d.create_date),
        "update_date": _iso(d.update_date),
    }


def page_result(records, total, current, size):
    pages = (total + size - 1) // size if size else 0
    return {
        "records": records,
        "total": total,
        "size": size,
        "current": current,
        "pages": pages,
    }
