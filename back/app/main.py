import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from . import result
from .auth import auth_dispatch
from .config import settings
from .exceptions import BusinessException
from .routers import directory, document, file, mail, resource, user

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(threadName)s] %(levelname)s %(name)s - %(message)s",
)

app = FastAPI(title="magicFeather")

# 先注册鉴权，再注册 CORS，使 CORS 位于最外层以优先处理预检请求
app.middleware("http")(auth_dispatch)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_allowed_origins.split(",") if o.strip()],
    allow_credentials=settings.cors_allow_credentials,
    allow_methods=[m.strip() for m in settings.cors_allowed_methods.split(",") if m.strip()],
    allow_headers=[h.strip() for h in settings.cors_allowed_headers.split(",") if h.strip()],
    max_age=settings.cors_max_age,
)


@app.exception_handler(BusinessException)
async def business_exception_handler(request, exc: BusinessException):
    return JSONResponse(status_code=200, content=result.error_of(exc))


@app.exception_handler(Exception)
async def generic_exception_handler(request, exc: Exception):
    logging.getLogger(__name__).exception("未知错误")
    return JSONResponse(status_code=200, content=result.error(str(exc)))


app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(directory.router, prefix="/directory", tags=["directory"])
app.include_router(document.router, prefix="/document", tags=["document"])
app.include_router(resource.router, prefix="/resource", tags=["resource"])
app.include_router(file.router, prefix="/file", tags=["file"])
app.include_router(mail.router, prefix="/mail", tags=["mail"])
