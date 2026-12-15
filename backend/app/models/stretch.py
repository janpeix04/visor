import uuid
from datetime import UTC, datetime

from geoalchemy2 import Geometry, WKBElement
from geoalchemy2.shape import to_shape
from sqlalchemy import text
from sqlmodel import BigInteger, DateTime, Field

from app.schemas.stretches import StretchBase


class Stretch(StretchBase, table=True):
    model_config = {"arbitrary_types_allowed": True}  # noqa: RUF012

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(
        sa_type=DateTime(timezone=True), default_factory=lambda: datetime.now(UTC)
    )
    season_id: int = Field(
        foreign_key="season.id",
        nullable=False,
        default=3,
        sa_column_kwargs={"server_default": text("3")},
    )
    # IGN ids (id_tramo / id_vial) do not fit in a 32-bit integer
    source_id: int = Field(sa_type=BigInteger, nullable=False, unique=True)
    street_id: int = Field(sa_type=BigInteger, nullable=False, index=True)
    geom: WKBElement = Field(
        sa_type=Geometry(
            geometry_type="MULTILINESTRING", srid=4326, spatial_index=True
        ),
        nullable=False,
    )

    @property
    def coordinates(self) -> list[list[tuple[float, float]]]:
        return [
            [(round(x, 6), round(y, 6)) for x, y in line.coords]
            for line in to_shape(self.geom).geoms
        ]
