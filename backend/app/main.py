from fastapi import FastAPI

from app.api.main import api_router
from app.core.config import settings
from app.schemas.util import HealthCheck

app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
)

app.include_router(api_router, prefix=settings.API_PREFIX)


@app.get("/healthcheck/", response_model=HealthCheck, tags=["status"])
def health_check():
    return HealthCheck(
        title=settings.API_TITLE,
        description=settings.API_DESCRIPTION,
        version=settings.API_VERSION,
    )
