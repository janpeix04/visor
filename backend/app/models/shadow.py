import uuid

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


class Shadow(SQLModel, table=True):
    """Share of a stretch's length in shadow during a season (0-100 %)."""

    __table_args__ = (UniqueConstraint("stretch_id", "season_id"),)

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    stretch_id: uuid.UUID = Field(foreign_key="stretch.id", nullable=False, index=True)
    season_id: int = Field(foreign_key="season.id", nullable=False)
    percentage: float = Field(nullable=False)
