from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.season import Season
from app.models.stretch import Stretch
from app.schemas.season import SeasonName, SelectableSeason


async def get_stretches(
    session: AsyncSession,
    *,
    season: SelectableSeason | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Stretch]:
    statement = select(Stretch).order_by(Stretch.source_id).offset(skip).limit(limit)
    if season is not None:
        statement = statement.join(Season, Stretch.season_id == Season.id).where(
            Season.name.in_([season.value, SeasonName.ALL_YEAR.value])
        )
    return list((await session.exec(statement)).all())


async def create_stretches(
    session: AsyncSession, stretches: list[Stretch]
) -> list[Stretch]:
    session.add_all(stretches)
    await session.commit()
    return stretches
