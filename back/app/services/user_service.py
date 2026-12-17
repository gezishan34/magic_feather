import re
from datetime import datetime

from ..constants import ExceptionCell, RedisConstant
from ..context import get_account, get_user_id
from ..exceptions import biz_error
from ..models import User
from ..redis_client import redis_client
from ..security import create_token, get_account as auto_account_fn, hash_password
from ..vo import page_result, user_vo

EMAIL_RE = r"^[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+(\.[a-zA-Z0-9_-]+)+$"


def _auto_account() -> str:
    key = RedisConstant.USER_KEY + "nextAccount"
    next_account = redis_client.get(key)
    if next_account is None or next_account == "":
        next_account = "1"
        redis_client.set(key, next_account)
    num = int(next_account)
    redis_client.set(key, str(num + 1))
    return auto_account_fn(num)


def add_user(db, dto):
    email = dto.email
    if not email:
        raise biz_error(ExceptionCell.PARAMETER_ERROR, "邮箱不能为空")
    if not re.fullmatch(EMAIL_RE, email):
        raise biz_error(ExceptionCell.PARAMETER_ERROR, "邮箱格式不正确")

    code = dto.code
    if not code:
        raise biz_error(ExceptionCell.PARAMETER_ERROR, "请输入验证码")

    key = RedisConstant.EMAIL_CODE_KEY + email
    stored = redis_client.get(key)
    if stored is None:
        raise biz_error(ExceptionCell.PARAMETER_ERROR, "验证码已过期，请重新获取")
    if stored != code:
        raise biz_error(ExceptionCell.PARAMETER_ERROR, "验证码错误")
    redis_client.delete(key)

    exists = db.query(User).filter(User.email == email).first()
    if exists is not None:
        raise biz_error(ExceptionCell.REPETITION, "该邮箱已被注册")

    now = datetime.now()
    user = User(
        account=_auto_account(),
        name=dto.name,
        password=hash_password(dto.password) if dto.password is not None else None,
        gender=dto.gender if dto.gender is not None else 0,
        user_rank=dto.user_rank if dto.user_rank is not None else 0,
        phone=dto.phone,
        email=email,
        info=dto.info,
        avatar=dto.avatar,
        point=dto.point if dto.point is not None else 0,
        create_date=now,
        update_date=now,
    )
    db.add(user)
    db.commit()


def get_user_by_id(db, user_id):
    if user_id is None:
        user_id = get_user_id()
    user = db.get(User, user_id)
    return user_vo(user) if user is not None else None


def get_user_by_account(db, account):
    if account is None:
        account = get_account()
    user = db.query(User).filter(User.account == account).first()
    if user is None:
        raise biz_error(ExceptionCell.ACCOUNT_NOT_FOUND)
    return user_vo(user)


def query_page(db, current, size):
    total = db.query(User).count()
    users = (
        db.query(User)
        .order_by(User.user_id)
        .offset((current - 1) * size)
        .limit(size)
        .all()
    )
    return page_result([user_vo(u) for u in users], total, current, size)


def update_user_by_id(db, dto):
    user_id = dto.user_id if dto.user_id is not None else get_user_id()
    user = db.get(User, user_id)
    if user is None:
        return

    if dto.name is not None:
        user.name = dto.name
    if dto.account is not None:
        user.account = dto.account
    if dto.gender is not None:
        user.gender = dto.gender
    if dto.user_rank is not None:
        user.user_rank = dto.user_rank
    if dto.phone is not None:
        user.phone = dto.phone
    if dto.email is not None:
        user.email = dto.email
    if dto.info is not None:
        user.info = dto.info
    if dto.avatar is not None:
        user.avatar = dto.avatar
    if dto.point is not None:
        user.point = dto.point
    user.update_date = datetime.now()
    db.commit()


def delete_user_by_id(db, user_id):
    user = db.get(User, user_id)
    if user is not None:
        db.delete(user)
        db.commit()


def login(db, dto):
    login_num = dto.login_num
    target = db.query(User).filter(User.account == login_num).first()
    if target is None:
        target = db.query(User).filter(User.email == login_num).first()
        if target is None:
            raise biz_error(ExceptionCell.USER_NOT_FOUND)
        if hash_password(dto.password) != target.password:
            raise biz_error(ExceptionCell.PASSWORD_ERROR)
    else:
        if hash_password(dto.password) != target.password:
            raise biz_error(ExceptionCell.PASSWORD_ERROR)

    return create_token(target.user_id, target.account)


def update_password(db, dto):
    login_num = dto.login_num
    if login_num is None:
        login_num = get_account()

    pass_text = dto.password or ""
    if len(pass_text) > 20 or len(pass_text) < 6:
        raise biz_error(
            ExceptionCell.PASSWORD_ILL,
            f"密码长度应在[6,20]范围内，您的密码长度为：{len(pass_text)}",
        )

    hashed = hash_password(pass_text)
    user = db.query(User).filter(User.account == login_num).first()
    if user is not None:
        user.password = hashed
        db.commit()


def login_by_email_code(db, dto):
    email = dto.login_num
    if email is None or not re.fullmatch(EMAIL_RE, email):
        raise biz_error(ExceptionCell.USER_NOT_FOUND, "请输入有效的邮箱地址")

    code = dto.code
    if not code:
        raise biz_error(ExceptionCell.PASSWORD_ERROR, "请输入验证码")

    key = RedisConstant.EMAIL_CODE_KEY + email
    stored = redis_client.get(key)
    if stored is None:
        raise biz_error(ExceptionCell.PASSWORD_ERROR, "验证码已过期，请重新获取")
    if stored != code:
        raise biz_error(ExceptionCell.PASSWORD_ERROR, "验证码错误")
    redis_client.delete(key)

    target = db.query(User).filter(User.email == email).first()
    if target is None:
        raise biz_error(ExceptionCell.USER_NOT_FOUND, "该邮箱未注册")

    return create_token(target.user_id, target.account)
