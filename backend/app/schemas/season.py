from enum import Enum


class SeasonName(str, Enum):
    WINTER = "winter"
    SUMMER = "summer"
    ALL_YEAR = "all year"


class SelectableSeason(str, Enum):
    """Seasons a user can pick; "all year" content is always included."""

    WINTER = SeasonName.WINTER.value
    SUMMER = SeasonName.SUMMER.value
