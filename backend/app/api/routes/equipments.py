from typing import Annotated

from fastapi import Query

from app.core.routing import APIRouter
from app.crud.equipment import get_equipments
from app.deps.auth import SessionDep
from app.schemas.equipments import EquipmentCategory, EquipmentPublic, EquipmentType
from app.schemas.season import SelectableSeason

router = APIRouter(prefix="/equipments", tags=["equipments"])


@router.get("/", response_model=list[EquipmentPublic])
async def list_equipments(
    session: SessionDep,
    category: EquipmentCategory | None = None,
    type: EquipmentType | None = None,
    season: SelectableSeason | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=1000)] = 100,
):
    return await get_equipments(
        session, category=category, type=type, season=season, skip=skip, limit=limit
    )
