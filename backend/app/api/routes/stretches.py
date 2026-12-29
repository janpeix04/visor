from typing import Annotated

from fastapi import Query

from app.core.routing import APIRouter
from app.crud.shadow import get_season_shadows
from app.crud.slope import get_stretch_slopes
from app.crud.stretch import get_stretches
from app.crud.temperature import get_season_temperatures
from app.deps.auth import SessionDep
from app.models.stretch import Stretch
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
    stretches = await get_stretches(session, season=season, skip=skip, limit=limit)
    temperatures = await get_season_temperatures(session, season) if season else {}
    shadows = await get_season_shadows(session, season) if season else {}
    slopes = await get_stretch_slopes(session)

    def public(stretch: Stretch) -> StretchPublic:
        slope = slopes.get(stretch.id)
        return StretchPublic.model_validate(
            stretch,
            update={
                "temperature": temperatures.get(stretch.id),
                "shadow": shadows.get(stretch.id),
                "mean_slope": slope.mean_slope if slope else None,
                "max_slope": slope.max_slope if slope else None,
                "elevation_difference": slope.elevation_difference if slope else None,
            },
        )

    return [public(stretch) for stretch in stretches]
