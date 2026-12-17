import os

import uvicorn

from app.config import settings


def _run_migrations():
    from alembic import command
    from alembic.config import Config

    command.upgrade(Config("alembic.ini"), "head")


if __name__ == "__main__":
    if os.getenv("AUTO_MIGRATE", "0") == "1":
        _run_migrations()
    uvicorn.run("app.main:app", host=settings.app_host, port=settings.app_port)
