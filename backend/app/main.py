from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel.ext.asyncio.session import AsyncSession

from app.api.main import api_router
from app.core.config import settings
from app.core.database import async_engine, init_bd
from app.schemas.util import HealthCheck


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncSession(async_engine) as session:
        await init_bd(session)
    yield


app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    lifespan=lifespan,
)

app.include_router(api_router, prefix=settings.API_PREFIX)


@app.get("/healthcheck/", response_model=HealthCheck, tags=["status"])
def health_check():
    return HealthCheck(
        title=settings.API_TITLE,
        description=settings.API_DESCRIPTION,
        version=settings.API_VERSION,
    )


origins = ["http://localhost:5173", "http://127.0.0.1:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
