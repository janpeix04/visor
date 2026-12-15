"""create temperature table

Revision ID: c5d2e9a41b76
Revises: 74782cda4568
Create Date: 2026-12-15 10:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "c5d2e9a41b76"
down_revision: str | Sequence[str] | None = "74782cda4568"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "temperature",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("stretch_id", sa.Uuid(), nullable=False),
        sa.Column("season_id", sa.Integer(), nullable=False),
        sa.Column("value", sa.Float(), nullable=False),
        sa.ForeignKeyConstraint(
            ["stretch_id"], ["stretch.id"], name="fk_temperature_stretch_id_stretch"
        ),
        sa.ForeignKeyConstraint(
            ["season_id"], ["season.id"], name="fk_temperature_season_id_season"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "stretch_id", "season_id", name="uq_temperature_stretch_id_season_id"
        ),
    )
    op.create_index(
        op.f("ix_temperature_stretch_id"), "temperature", ["stretch_id"], unique=False
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_temperature_stretch_id"), table_name="temperature")
    op.drop_table("temperature")
