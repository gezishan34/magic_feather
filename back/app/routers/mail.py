from fastapi import APIRouter

from .. import result
from ..schemas import EmailCodeDto
from ..services import mail_service

router = APIRouter()


@router.post("/sendCode")
def send_code(dto: EmailCodeDto):
    mail_service.send_verification_code(dto.email)
    return result.ok("验证码已发送，请查收邮件")


@router.post("/verifyCode")
def verify_code(dto: EmailCodeDto):
    return result.ok(mail_service.verify_code(dto.email, dto.code))
