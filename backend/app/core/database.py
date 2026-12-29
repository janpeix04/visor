from collections.abc import AsyncGenerator
from enum import Enum
from itertools import pairwise
from pathlib import Path

import shapefile
from geoalchemy2 import WKTElement
from pyproj import Transformer
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio.session import async_sessionmaker
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.core.config import settings
from app.crud.equipment import create_equipments, get_equipments
from app.crud.shadow import create_shadows, get_shadows
from app.crud.slope import create_slopes, get_slopes
from app.crud.stretch import create_stretches, get_stretches
from app.crud.temperature import create_temperatures, get_temperatures
from app.models.equipment import Equipment
from app.models.season import Season
from app.models.shadow import Shadow
from app.models.slope import Slope
from app.models.stretch import Stretch
from app.models.temperature import Temperature
from app.schemas.equipments import EquipmentCategory, EquipmentType
from app.schemas.stretches import (
    AllowedTraffic,
    CarriagewayType,
    PhysicalState,
    RoadOrder,
    StretchAccess,
    StretchOwner,
    StretchPosition,
    StretchSource,
    StretchType,
    SurfaceType,
    TrafficDirection,
)

# The shapefiles are ETRS89 / UTM 31N (see its .prj); the table stores WGS84.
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


# Values the stretch shapefile uses for "no data"
_NO_DATA = {"Desconocido", "No aplicable"}


def _optional[E: Enum](enum: type[E], value: str) -> E | None:
    value = value.strip()
    return None if value in _NO_DATA else enum(value)


def _read_stretches(shp_path: Path) -> list[Stretch]:
    """Map the street stretch shapefile to Stretch rows (stretch attributes only)."""
    stretches: list[Stretch] = []

    with shapefile.Reader(str(shp_path), encoding="utf-8") as reader:
        for sr in reader.shapeRecords():
            rec = sr.record.as_dict()
            points = sr.shape.points
            if not points:
                continue

            bounds = [*sr.shape.parts, len(points)]
            lines = []
            for start, end in pairwise(bounds):
                coords = ", ".join(
                    "{} {}".format(*TO_WGS84.transform(x, y))
                    for x, y in points[start:end]
                )
                lines.append(f"({coords})")

            lanes = rec["ncarriles"].strip()
            stretches.append(
                Stretch(
                    source_id=int(rec["id_tramo"]),
                    street_id=int(rec["id_vial"]),
                    type=StretchType(rec["tipo_tramd"].strip()),
                    carriageway=CarriagewayType(rec["calzadad"].strip()),
                    access=StretchAccess(rec["accesod"].strip()),
                    surface=SurfaceType(rec["firmed"].strip()),
                    lanes=int(lanes) if lanes.isdigit() else None,
                    direction=TrafficDirection(rec["sentidod"].strip()),
                    position=StretchPosition(rec["situaciond"].strip()),
                    physical_state=PhysicalState(rec["estadofisd"].strip()),
                    allowed_traffic=_optional(AllowedTraffic, rec["tipovehicd"]),
                    owner=_optional(StretchOwner, rec["titulard"]),
                    road_order=_optional(RoadOrder, rec["ordend"]),
                    source=_optional(StretchSource, rec["fuente_td"]),
                    geom=WKTElement(f"MULTILINESTRING({', '.join(lines)})", srid=4326),
                )
            )
    return stretches


async def _read_temperatures(
    session: AsyncSession, shp_path: Path
) -> list[Temperature]:
    """One winter and one summer Temperature per stretch of the shapefile.

    Features are linked to the stretch table through id_tramo (``tramos_m_1``).
    """
    seasons = {s.name: s.id for s in (await session.exec(select(Season))).all()}
    stretch_ids = {
        source_id: id_
        for source_id, id_ in (
            await session.exec(select(Stretch.source_id, Stretch.id))
        ).all()
    }

    temperatures: list[Temperature] = []
    with shapefile.Reader(str(shp_path), encoding="utf-8") as reader:
        for rec in reader.iterRecords():
            stretch_id = stretch_ids.get(int(rec["tramos_m_1"]))
            if stretch_id is None:
                continue
            for season, field in (("winter", "temp_inv_p"), ("summer", "temp_ver_p")):
                if rec[field] is None:
                    continue
                temperatures.append(
                    Temperature(
                        stretch_id=stretch_id,
                        season_id=seasons[season],
                        value=float(rec[field]),
                    )
                )
    return temperatures


async def _read_slopes(session: AsyncSession, shp_path: Path) -> list[Slope]:
    """One Slope per stretch of the shapefile, linked through id_tramo.

    Features without elevation data (SIN_DATOS: zero length, zero slope) are
    skipped, so those stretches simply have no slope.
    """
    stretch_ids = {
        source_id: id_
        for source_id, id_ in (
            await session.exec(select(Stretch.source_id, Stretch.id))
        ).all()
    }

    slopes: list[Slope] = []
    with shapefile.Reader(str(shp_path), encoding="utf-8") as reader:
        for rec in reader.iterRecords():
            stretch_id = stretch_ids.get(int(rec["id_tramo"]))
            method = (rec["METODO_P"] or "").strip()
            if stretch_id is None or method == "SIN_DATOS":
                continue
            slopes.append(
                Slope(
                    stretch_id=stretch_id,
                    mean_slope=float(rec["PEND_MEDIA"]),
                    max_slope=float(rec["PEND_MAX"]),
                    elevation_difference=float(rec["DESNIVEL"]),
                    method=method,
                )
            )
    return slopes


async def _read_shadows(session: AsyncSession, shp_path: Path) -> list[Shadow]:
    """One winter and one summer Shadow per stretch of the shapefile.

    Features are linked to the stretch table through id_tramo.
    pct_somb_1 is the winter shadow and pct_sombra the summer one.
    """
    seasons = {s.name: s.id for s in (await session.exec(select(Season))).all()}
    stretch_ids = {
        source_id: id_
        for source_id, id_ in (
            await session.exec(select(Stretch.source_id, Stretch.id))
        ).all()
    }

    shadows: list[Shadow] = []
    with shapefile.Reader(str(shp_path), encoding="utf-8") as reader:
        for rec in reader.iterRecords():
            stretch_id = stretch_ids.get(int(rec["id_tramo"]))
            if stretch_id is None:
                continue
            for season, field in (("winter", "pct_somb_1"), ("summer", "pct_sombra")):
                if rec[field] is None:
                    continue
                shadows.append(
                    Shadow(
                        stretch_id=stretch_id,
                        season_id=seasons[season],
                        percentage=float(rec[field]),
                    )
                )
    return shadows


async def init_bd(session: AsyncSession):
    """Seed each table from its shapefile when it is empty."""
    if not await get_equipments(session, limit=1):
        await create_equipments(session, _read_equipments(settings.EQUIPMENTS_SHP))
    if not await get_stretches(session, limit=1):
        await create_stretches(session, _read_stretches(settings.STRETCHES_SHP))
    if not await get_temperatures(session, limit=1):
        await create_temperatures(
            session, await _read_temperatures(session, settings.TEMPERATURES_SHP)
        )
    if not await get_slopes(session, limit=1):
        await create_slopes(session, await _read_slopes(session, settings.SLOPES_SHP))
    if not await get_shadows(session, limit=1):
        await create_shadows(
            session, await _read_shadows(session, settings.SHADOWS_SHP)
        )
