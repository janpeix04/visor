import uuid
from datetime import datetime
from enum import Enum

from pydantic import EmailStr
from sqlmodel import Field, SQLModel


class EquipmentCategory(str, Enum):
    SOCIAL = "Social"
    ADMINISTRATION = "Administración"
    CULTURAL = "Cultural"
    SPORTS = "Deportivo"
    HEALTH = "Sanitario"
    URBAN_SERVICES = "Servicios urbanos"
    MOBILITY = "Movilidad"
    SECURITY = "Seguridad"
    EDUCATION = "Educativo"
    COMMERCE = "Comercio"
    PUBLIC_SPACE = "Espacio público"
    OTHER = "Otro"


class EquipmentType(str, Enum):
    SENIOR_CENTER = "Centro de mayores"
    TOWN_HALL = "Ayuntamiento / Atención ciudadana"
    SOCIAL_SERVICES = "Servicios sociales"
    MUNICIPAL_TECHNICAL_OFFICE = "Oficina técnica municipal"
    MUNICIPAL_ARCHIVE = "Archivo municipal"
    LIBRARY = "Biblioteca"
    FOOTBALL_FIELD = "Campo de fútbol"
    GOLF_COURSE = "Campo de golf"
    PRIMARY_CARE_CENTER = "Centro de atención primaria"
    CULTURAL_CENTER = "Centro cultural"
    CEMETERY = "Cementerio"
    RECYCLING_CENTER = "Punto limpio"
    TAX_OFFICE = "Gestión tributaria"
    NATURAL_PARK_OFFICE = "Oficina parque natural"
    PARKING = "Aparcamiento"
    SPORTS_PAVILION = "Pabellón"
    GYM = "Gimnasio"
    PETANQUE_COURT = "Pistas de petanca"
    LOCAL_POLICE = "Policía local"
    PUBLIC_PRIMARY_SCHOOL = "Escola publica infantil i primaria"
    LEISURE = "Oci"
    PRIVATE_SCHOOL = "Escuela privada"
    SECONDARY_SCHOOL = "Escola publica secundaria"
    YOUTH_CENTER = "Espacio joven"
    SWIMMING_POOL = "Piscina"
    SPORTS_FACILITY = "Deportes"
    SUPERMARKET = "Supermercado"
    PHARMACY = "Farmacia"
    MARKET = "Mercado"
    SQUARE = "Plaza"
    OTHER = "Otro"


class EquipmentBase(SQLModel):
    name: str = Field(nullable=False, max_length=255)
    address: str = Field(nullable=False, max_length=255)
    schedule: str | None = Field(default=None, nullable=True)
    email: EmailStr | None = Field(default=None, nullable=True, index=True)
    phone: str | None = Field(default=None, nullable=True, max_length=9)
    category: EquipmentCategory = Field(nullable=False)
    type: EquipmentType = Field(nullable=False)


class EquipmentPublic(EquipmentBase):
    id: uuid.UUID
    created_at: datetime
    latitude: float
    longitude: float
