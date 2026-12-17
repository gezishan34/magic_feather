import jwt
from fastapi import Response
from fastapi.responses import JSONResponse

from . import result
from .config import settings
from .constants import ExceptionCell
from .context import clear_user_context, set_user_context
from .exceptions import BusinessException

EXCLUDED_PATHS = {"/user/login", "/user/loginByEmailCode", "/user/register"}


def _token_ill_response():
    ex = BusinessException(*ExceptionCell.TOKEN_ILL, "令牌解析出错")
    return JSONResponse(status_code=200, content=result.error_of(ex))


async def auth_dispatch(request, call_next):
    path = request.url.path
    if request.method == "OPTIONS" or path in EXCLUDED_PATHS or path.startswith("/mail"):
        return await call_next(request)

    token = request.headers.get(settings.jwt_token_name)
    if token is None:
        return _token_ill_response()

    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=["HS256"])
    except (jwt.ExpiredSignatureError, jwt.InvalidSignatureError):
        return Response(status_code=401)
    except Exception:
        return _token_ill_response()

    set_user_context(payload.get("userId"), payload.get("account"))
    try:
        response = await call_next(request)
    finally:
        clear_user_context()
    return response
