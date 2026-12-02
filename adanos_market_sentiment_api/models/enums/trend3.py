from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Trend3(str, Enum):
    """Flow momentum over the current 3 UTC days vs previous 3 UTC days using trades, volume, market breadth and
    liquidity; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


Trend3OrStr: TypeAlias = Annotated[Trend3 | str, open_enum_validator(Trend3)]
