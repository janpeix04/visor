"""create season table

Revision ID: a3c81f5e7b24
Revises: 47d531c02993
Create Date: 2026-12-11 10:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa
import sqlmodel
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "a3c81f5e7b24"
down_revision: str | Sequence[str] | None = "47d531c02993"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

ALL_YEAR_ID = 3


def upgrade() -> None:
    """Upgrade schema."""
    season = op.create_table(
        "season",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sqlmodel.sql.sqltypes.AutoString(length=50), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
    )
    op.bulk_insert(
        season,
        [
            {"id": 1, "name": "winter"},
            {"id": 2, "name": "summer"},
            {"id": ALL_YEAR_ID, "name": "all year"},
        ],
    )
    # keep the serial sequence in sync with the explicit ids
    op.execute("SELECT setval(pg_get_serial_sequence('season', 'id'), 3)")

    # existing equipment rows get "all year" through the server default
    op.add_column(
        "equipment",
        sa.Column(
            "season_id",
            sa.Integer(),
            nullable=False,
            server_default=sa.text(str(ALL_YEAR_ID)),
        ),
    )
    op.create_foreign_key(
        "fk_equipment_season_id_season", "equipment", "season", ["season_id"], ["id"]
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint("fk_equipment_season_id_season", "equipment", type_="foreignkey")
    op.drop_column("equipment", "season_id")
    op.drop_table("season")
