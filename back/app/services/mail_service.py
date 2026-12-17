import logging
import random
import smtplib
from email.header import Header
from email.mime.text import MIMEText

from ..config import settings
from ..constants import ExceptionCell, RedisConstant
from ..exceptions import biz_error
from ..redis_client import redis_client

logger = logging.getLogger(__name__)


def send_verification_code(email: str) -> str:
    code = str(random.randint(0, 999999)).zfill(6)
    expire_minutes = settings.mail_code_expire_minutes

    try:
        msg = MIMEText(
            f"您的验证码是：{code}\n\n验证码有效期为{expire_minutes}分钟，请勿泄露给他人。\n\n如非本人操作，请忽略此邮件。",
            "plain",
            "utf-8",
        )
        msg["From"] = settings.mail_username
        msg["To"] = email
        msg["Subject"] = Header("魔法羽毛 - 邮箱验证码", "utf-8")

        server = smtplib.SMTP(settings.mail_host, settings.mail_port)
        server.starttls()
        server.login(settings.mail_username, settings.mail_password)
        server.sendmail(settings.mail_username, [email], msg.as_string())
        server.quit()
    except Exception as exc:
        logger.exception("发送邮件失败，邮箱：%s", email)
        raise biz_error(ExceptionCell.RESOURCE_POST_FAILED, "邮件发送失败，请稍后重试")

    key = RedisConstant.EMAIL_CODE_KEY + email
    redis_client.setex(key, expire_minutes * 60, code)
    return code


def verify_code(email: str, code: str) -> bool:
    if email is None or code is None:
        return False

    key = RedisConstant.EMAIL_CODE_KEY + email
    stored = redis_client.get(key)
    if stored is None:
        return False

    if stored == code:
        redis_client.delete(key)
        return True
    return False
