import uuid
from datetime import UTC, datetime

from geoalchemy2 import Geometry, WKBElement
from geoalchemy2.shape import to_shape
from sqlmodel import DateTime, Field

from app.schemas.equipments import EquipmentBase


class Equipment(EquipmentBase, table=True):
    model_config = {"arbitrary_types_allowed": True}  # noqa: RUF012

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(
        sa_type=DateTime(timezone=True), default_factory=lambda: datetime.now(UTC)
    )
    geom: WKBElement = Field(
        sa_type=Geometry(geometry_type="POINT", srid=4326, spatial_index=True),
        nullable=False,
    )

    @property
    def latitude(self) -> float:
        return to_shape(self.geom).y

    @property
    def longitude(self) -> float:
        return to_shape(self.geom).x
