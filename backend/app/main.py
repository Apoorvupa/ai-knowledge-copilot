from fastapi import FastAPI

from app.core.config import settings
from app.core.app_logging import setup_logging
from app.api.v1 import health

setup_logging()

app = FastAPI(title=settings.APP_NAME)

app.include_router(
    health.router,
    prefix=settings.API_V1_PREFIX
)
