import uuid

from sqlmodel import Field, SQLModel


class Slope(SQLModel, table=True):
    """Slope of a stretch, derived from a 10 m DEM (percentages, elevation in m)."""

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    stretch_id: uuid.UUID = Field(
        foreign_key="stretch.id", nullable=False, unique=True, index=True
    )
    mean_slope: float = Field(nullable=False)
    max_slope: float = Field(nullable=False)
    # Signed: end elevation minus start elevation, following the stretch geometry
    elevation_difference: float = Field(nullable=False)
    method: str = Field(nullable=False, max_length=30)
