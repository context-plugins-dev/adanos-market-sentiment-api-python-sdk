from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Trend4(str, Enum):
    """Activity momentum over the current 3 UTC days vs previous 3 UTC days using mentions, upvotes and subreddit
    breadth; not price movement. For ``from``/``to``, anchors at ``to`` (or now when ``to`` is today)."""

    RISING = "rising"
    FALLING = "falling"
    STABLE = "stable"

    __str__ = str.__str__


Trend4OrStr: TypeAlias = Annotated[Trend4 | str, open_enum_validator(Trend4)]
