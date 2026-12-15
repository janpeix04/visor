from typing import Annotated

from fastapi import Query

from app.core.routing import APIRouter
from app.crud.stretch import get_stretches
from app.deps.auth import SessionDep
from app.schemas.season import SelectableSeason
from app.schemas.stretches import StretchPublic

router = APIRouter(prefix="/stretches", tags=["stretches"])


@router.get("/", response_model=list[StretchPublic])
async def list_stretches(
    session: SessionDep,
    season: SelectableSeason | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=5000)] = 100,
):
    return await get_stretches(session, season=season, skip=skip, limit=limit)
