import uuid

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.slope import Slope


async def get_slopes(session: AsyncSession, *, limit: int = 100) -> list[Slope]:
    statement = select(Slope).limit(limit)
    return list((await session.exec(statement)).all())


async def create_slopes(session: AsyncSession, slopes: list[Slope]) -> list[Slope]:
    session.add_all(slopes)
    await session.commit()
    return slopes


async def get_stretch_slopes(session: AsyncSession) -> dict[uuid.UUID, Slope]:
    """Slope of every stretch that has one, by stretch id."""
    return {s.stretch_id: s for s in (await session.exec(select(Slope))).all()}
