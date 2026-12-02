from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Trend6(str, Enum):
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days, not price movement."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


Trend6OrStr: TypeAlias = Annotated[Trend6 | str, open_enum_validator(Trend6)]
