from collections.abc import AsyncGenerator
from pathlib import Path

import shapefile
from geoalchemy2 import WKTElement
from pyproj import Transformer
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio.session import async_sessionmaker
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.config import settings
from app.crud.equipment import create_equipments, get_equipments
from app.models.equipment import Equipment
from app.schemas.equipments import EquipmentCategory, EquipmentType

# The shapefile is ETRS89 / UTM 31N (see its .prj); the table stores WGS84.
TO_WGS84 = Transformer.from_crs("EPSG:25831", "EPSG:4326", always_xy=True)

async_engine = create_async_engine(settings.DATABASE_URL, pool_size=10, max_overflow=10)


async def get_session() -> AsyncGenerator[AsyncSession]:
    async_session = async_sessionmaker(
        bind=async_engine, class_=AsyncSession, expire_on_commit=False
    )

    async with async_session() as session:
        yield session


def _clean(value: str | None) -> str | None:
    value = " ".join((value or "").split())
    return value or None


def _read_equipments(shp_path: Path) -> list[Equipment]:
    """Map the shapefile features to Equipment rows, skipping redundant ones."""
    seen_names: set[tuple[str, str]] = set()
    seen_points: set[tuple[float, float]] = set()
    equipments: list[Equipment] = []

    with shapefile.Reader(str(shp_path), encoding="utf-8") as reader:
        for sr in reader.shapeRecords():
            rec = sr.record.as_dict()
            name = _clean(rec["TITOL"])
            address = _clean(rec["ADREÇA"])
            if not name or not address or not sr.shape.points:
                continue

            lon, lat = TO_WGS84.transform(*sr.shape.points[0])
            key = (name.casefold(), address.casefold())
            point = (round(lon, 6), round(lat, 6))
            if key in seen_names or point in seen_points:
                continue
            seen_names.add(key)
            seen_points.add(point)

            phone = _clean(rec["TELEFON1"])
            equipments.append(
                Equipment(
                    name=name,
                    address=address,
                    schedule=_clean(rec["HORARI"]),
                    email=_clean(rec["EMAIL1"]),
                    phone=phone.replace(" ", "") if phone else None,
                    category=EquipmentCategory(rec["CATEGORIA"].strip()),
                    type=EquipmentType(rec["TIPO"].strip()),
                    geom=WKTElement(f"POINT({lon} {lat})", srid=4326),
                )
            )
    return equipments


async def init_bd(session: AsyncSession):
    """Seed the equipment table from the shapefile when it is empty."""
    if await get_equipments(session, limit=1):
        return
    await create_equipments(session, _read_equipments(settings.EQUIPMENTS_SHP))
