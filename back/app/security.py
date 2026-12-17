import time

import jwt

from .config import settings
from .sm3 import sm3_hash


def hash_password(plain: str) -> str:
    return sm3_hash(plain.encode("utf-8"))


def create_token(user_id, account) -> str:
    payload = {
        "userId": user_id,
        "account": account,
        "exp": int(time.time()) + settings.jwt_ttl_ms // 1000,
    }
    return jwt.encode(payload, settings.jwt_secret_key, algorithm="HS256")


def get_account(next_account: int) -> str:
    num_str = str(next_account)
    if len(num_str) < 10:
        acc_num = "0" * (10 - len(num_str)) + num_str
    else:
        acc_num = num_str[:10]
    return "MF" + acc_num
