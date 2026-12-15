"""create stretch table

Revision ID: 74782cda4568
Revises: a3c81f5e7b24
Create Date: 2026-12-14 17:30:00.000000

"""

from collections.abc import Sequence

import geoalchemy2
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "74782cda4568"
down_revision: str | Sequence[str] | None = "a3c81f5e7b24"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

ALL_YEAR_ID = 3

ENUMS = {
    "stretchtype": ("TRUNK", "JUNCTION", "ROUNDABOUT"),
    "carriagewaytype": ("SINGLE", "DUAL"),
    "stretchaccess": ("FREE",),
    "surfacetype": ("PAVED", "SURFACE_TREATED", "UNTREATED"),
    "trafficdirection": ("TWO_WAY", "ONE_WAY"),
    "stretchposition": ("SURFACE", "ELEVATED", "FORD"),
    "physicalstate": ("IN_SERVICE",),
    "allowedtraffic": (
        "ALL",
        "PEDESTRIAN_BICYCLE",
        "PEDESTRIAN_ONLY",
        "VEHICLE_ONLY",
    ),
    "stretchowner": (
        "TOWN_COUNCIL",
        "PROVINCIAL_COUNCIL",
        "AUTONOMOUS_COMMUNITY",
        "STATE",
    ),
    "roadorder": ("PRIMARY", "SECONDARY", "TERTIARY", "UNCATALOGUED"),
    "stretchsource": ("IGN", "CADASTRE"),
}


def _enum(name: str) -> sa.Enum:
    return sa.Enum(*ENUMS[name], name=name)


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "stretch",
        sa.Column("source_id", sa.BigInteger(), nullable=False),
        sa.Column("street_id", sa.BigInteger(), nullable=False),
        sa.Column("type", _enum("stretchtype"), nullable=False),
        sa.Column("carriageway", _enum("carriagewaytype"), nullable=False),
        sa.Column("access", _enum("stretchaccess"), nullable=False),
        sa.Column("surface", _enum("surfacetype"), nullable=False),
        sa.Column("lanes", sa.Integer(), nullable=True),
        sa.Column("direction", _enum("trafficdirection"), nullable=False),
        sa.Column("position", _enum("stretchposition"), nullable=False),
        sa.Column("physical_state", _enum("physicalstate"), nullable=False),
        sa.Column("allowed_traffic", _enum("allowedtraffic"), nullable=True),
        sa.Column("owner", _enum("stretchowner"), nullable=True),
        sa.Column("road_order", _enum("roadorder"), nullable=True),
        sa.Column("source", _enum("stretchsource"), nullable=True),
        sa.Column(
            "geom",
            geoalchemy2.types.Geometry(
                geometry_type="MULTILINESTRING",
                srid=4326,
                dimension=2,
                from_text="ST_GeomFromEWKT",
                name="geometry",
                nullable=False,
            ),
            nullable=False,
        ),
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column(
            "season_id",
            sa.Integer(),
            nullable=False,
            server_default=sa.text(str(ALL_YEAR_ID)),
        ),
        sa.ForeignKeyConstraint(
            ["season_id"], ["season.id"], name="fk_stretch_season_id_season"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("source_id"),
    )
    op.create_index(
        op.f("ix_stretch_street_id"), "stretch", ["street_id"], unique=False
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_stretch_street_id"), table_name="stretch")
    op.drop_table("stretch")
    for name in ENUMS:
        sa.Enum(name=name).drop(op.get_bind(), checkfirst=True)
