"""create shadow table

Revision ID: e8f3b2c94d17
Revises: d7e4a1b83c59
Create Date: 2026-12-29 18:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "e8f3b2c94d17"
down_revision: str | Sequence[str] | None = "d7e4a1b83c59"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "shadow",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("stretch_id", sa.Uuid(), nullable=False),
        sa.Column("season_id", sa.Integer(), nullable=False),
        sa.Column("percentage", sa.Float(), nullable=False),
        sa.ForeignKeyConstraint(
            ["stretch_id"], ["stretch.id"], name="fk_shadow_stretch_id_stretch"
        ),
        sa.ForeignKeyConstraint(
            ["season_id"], ["season.id"], name="fk_shadow_season_id_season"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "stretch_id", "season_id", name="uq_shadow_stretch_id_season_id"
        ),
    )
    op.create_index(
        op.f("ix_shadow_stretch_id"), "shadow", ["stretch_id"], unique=False
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_shadow_stretch_id"), table_name="shadow")
    op.drop_table("shadow")
