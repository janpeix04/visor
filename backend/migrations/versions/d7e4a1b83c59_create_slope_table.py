"""create slope table

Revision ID: d7e4a1b83c59
Revises: c5d2e9a41b76
Create Date: 2026-12-15 19:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "d7e4a1b83c59"
down_revision: str | Sequence[str] | None = "c5d2e9a41b76"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "slope",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("stretch_id", sa.Uuid(), nullable=False),
        sa.Column("mean_slope", sa.Float(), nullable=False),
        sa.Column("max_slope", sa.Float(), nullable=False),
        sa.Column("elevation_difference", sa.Float(), nullable=False),
        sa.Column("method", sa.String(length=30), nullable=False),
        sa.ForeignKeyConstraint(
            ["stretch_id"], ["stretch.id"], name="fk_slope_stretch_id_stretch"
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_slope_stretch_id"), "slope", ["stretch_id"], unique=True)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_slope_stretch_id"), table_name="slope")
    op.drop_table("slope")
