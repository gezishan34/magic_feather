def ok(data=None):
    return {"code": 1, "msg": "success", "context": None, "data": data}


def error(msg):
    return {"code": 0, "msg": msg, "context": None, "data": None}


def error_of(ex):
    return {"code": ex.code, "msg": ex.message, "context": ex.context, "data": None}
