from fastapi import FastAPI

from app.core.api.middleware import register_middlewares
from app.core.api.settings import OPENAPI_TAGS, settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_title,
        description=settings.app_description,
        version=settings.app_version,
        openapi_tags=OPENAPI_TAGS,
    )

    register_middlewares(app)

    return app
