import uuid
from typing import Any

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.equipment import Equipment
from app.models.season import Season
from app.schemas.equipments import EquipmentCategory, EquipmentType
from app.schemas.season import SeasonName, SelectableSeason


async def get_equipment(
    session: AsyncSession, equipment_id: uuid.UUID
) -> Equipment | None:
    return await session.get(Equipment, equipment_id)


async def get_equipments(
    session: AsyncSession,
    *,
    category: EquipmentCategory | None = None,
    type: EquipmentType | None = None,
    season: SelectableSeason | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Equipment]:
    statement = select(Equipment).order_by(Equipment.name).offset(skip).limit(limit)
    if category is not None:
        statement = statement.where(Equipment.category == category)
    if type is not None:
        statement = statement.where(Equipment.type == type)
    if season is not None:
        statement = statement.join(Season, Equipment.season_id == Season.id).where(
            Season.name.in_([season.value, SeasonName.ALL_YEAR.value])
        )
    return list((await session.exec(statement)).all())


async def create_equipment(session: AsyncSession, equipment: Equipment) -> Equipment:
    session.add(equipment)
    await session.commit()
    await session.refresh(equipment)
    return equipment


async def create_equipments(
    session: AsyncSession, equipments: list[Equipment]
) -> list[Equipment]:
    session.add_all(equipments)
    await session.commit()
    return equipments


async def update_equipment(
    session: AsyncSession, equipment: Equipment, data: dict[str, Any]
) -> Equipment:
    equipment.sqlmodel_update(data)
    session.add(equipment)
    await session.commit()
    await session.refresh(equipment)
    return equipment


async def delete_equipment(session: AsyncSession, equipment: Equipment) -> None:
    await session.delete(equipment)
    await session.commit()
