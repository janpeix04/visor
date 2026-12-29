import uuid
from datetime import datetime
from enum import Enum

from sqlmodel import Field, SQLModel

# Enum values are the descriptions used by the IGN road network shapefile
# (the "*d" columns). "Desconocido" / "No aplicable" are stored as NULL.


class StretchType(str, Enum):
    TRUNK = "Troncal"
    JUNCTION = "Nudo"
    ROUNDABOUT = "Rotonda"


class CarriagewayType(str, Enum):
    SINGLE = "Única"
    DUAL = "Duplicada o superior"


class StretchAccess(str, Enum):
    FREE = "Libre"


class SurfaceType(str, Enum):
    PAVED = "Pavimentado"
    SURFACE_TREATED = "Tratamiento superficial"
    UNTREATED = "Sin tratamiento superficial"


class TrafficDirection(str, Enum):
    TWO_WAY = "Doble"
    ONE_WAY = "Único"


class StretchPosition(str, Enum):
    SURFACE = "En superficie"
    ELEVATED = "Elevado"
    FORD = "En vado"


class PhysicalState(str, Enum):
    IN_SERVICE = "En servicio"


class AllowedTraffic(str, Enum):
    ALL = "Peatón+bici+vehículo"
    PEDESTRIAN_BICYCLE = "Peatón+bici"
    PEDESTRIAN_ONLY = "Solo peatón"
    VEHICLE_ONLY = "Solo vehículo"


class StretchOwner(str, Enum):
    TOWN_COUNCIL = "Ayuntamiento"
    PROVINCIAL_COUNCIL = "Diputación Provincial"
    AUTONOMOUS_COMMUNITY = "Comunidad Autónoma"
    STATE = "Administración General del Estado"


class RoadOrder(str, Enum):
    PRIMARY = "Principal"
    SECONDARY = "Segundo orden"
    TERTIARY = "Tercer orden"
    UNCATALOGUED = "No catalogada"


class StretchSource(str, Enum):
    IGN = "Instituto Geográfico Nacional"
    CADASTRE = "Dirección General del Catastro"


class StretchBase(SQLModel):
    source_id: int
    street_id: int
    type: StretchType = Field(nullable=False)
    carriageway: CarriagewayType = Field(nullable=False)
    access: StretchAccess = Field(nullable=False)
    surface: SurfaceType = Field(nullable=False)
    lanes: int | None = Field(default=None, nullable=True)
    direction: TrafficDirection = Field(nullable=False)
    position: StretchPosition = Field(nullable=False)
    physical_state: PhysicalState = Field(nullable=False)
    allowed_traffic: AllowedTraffic | None = Field(default=None, nullable=True)
    owner: StretchOwner | None = Field(default=None, nullable=True)
    road_order: RoadOrder | None = Field(default=None, nullable=True)
    source: StretchSource | None = Field(default=None, nullable=True)


class StretchPublic(StretchBase):
    id: uuid.UUID
    created_at: datetime
    coordinates: list[list[tuple[float, float]]]
    temperature: float | None = None
    shadow: float | None = None
    mean_slope: float | None = None
    max_slope: float | None = None
    elevation_difference: float | None = None
