import contextvars

_user_id = contextvars.ContextVar("user_id", default=None)
_account = contextvars.ContextVar("account", default=None)


def set_user_context(user_id, account):
    _user_id.set(user_id)
    _account.set(account)


def clear_user_context():
    _user_id.set(None)
    _account.set(None)


def get_user_id():
    return _user_id.get()


def get_account():
    return _account.get()
