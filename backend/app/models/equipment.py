import uuid
from datetime import UTC, datetime

from sqlmodel import DateTime, Field

from app.schemas.equipments import EquipmentBase


class Equipment(EquipmentBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(
        sa_type=DateTime(timezone=True), default_factory=lambda: datetime.now(UTC)
    )
