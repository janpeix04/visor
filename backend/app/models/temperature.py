import uuid

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


class Temperature(SQLModel, table=True):
    __table_args__ = (UniqueConstraint("stretch_id", "season_id"),)

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    stretch_id: uuid.UUID = Field(foreign_key="stretch.id", nullable=False, index=True)
    season_id: int = Field(foreign_key="season.id", nullable=False)
    value: float = Field(nullable=False)
