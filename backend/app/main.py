from fastapi import FastAPI

from app.core.config import settings
from app.core.app_logging import setup_logging

# ✅ Import routers correctly
from app.api.v1.health import router as health_router
from app.api.v1.chat import router as chat_router
from app.api.v1.admin import router as admin_router


setup_logging()

app = FastAPI(title=settings.APP_NAME)

app.include_router(
    health_router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    chat_router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    admin_router,
    prefix=settings.API_V1_PREFIX
)