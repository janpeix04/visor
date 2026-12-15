import uuid

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.season import Season
from app.models.temperature import Temperature
from app.schemas.season import SelectableSeason


async def get_temperatures(session: AsyncSession, *, limit: int = 100):
    statement = select(Temperature).limit(limit)
    return list((await session.exec(statement)).all())


async def create_temperatures(
    session: AsyncSession, temperatures: list[Temperature]
) -> list[Temperature]:
    session.add_all(temperatures)
    await session.commit()
    return temperatures


async def get_season_temperatures(
    session: AsyncSession, season: SelectableSeason
) -> dict[uuid.UUID, float]:
    """Temperature of every stretch in the given season, by stretch id."""
    statement = (
        select(Temperature.stretch_id, Temperature.value)
        .join(Season, Temperature.season_id == Season.id)
        .where(Season.name == season.value)
    )
    return dict((await session.exec(statement)).all())
