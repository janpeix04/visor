import uuid

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.season import Season
from app.models.shadow import Shadow
from app.schemas.season import SelectableSeason


async def get_shadows(session: AsyncSession, *, limit: int = 100) -> list[Shadow]:
    statement = select(Shadow).limit(limit)
    return list((await session.exec(statement)).all())


async def create_shadows(session: AsyncSession, shadows: list[Shadow]) -> list[Shadow]:
    session.add_all(shadows)
    await session.commit()
    return shadows


async def get_season_shadows(
    session: AsyncSession, season: SelectableSeason
) -> dict[uuid.UUID, float]:
    """Shadow percentage of every stretch in the given season, by stretch id."""
    statement = (
        select(Shadow.stretch_id, Shadow.percentage)
        .join(Season, Shadow.season_id == Season.id)
        .where(Season.name == season.value)
    )
    return dict((await session.exec(statement)).all())
