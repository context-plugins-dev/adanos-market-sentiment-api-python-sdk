from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketStatus1(str, Enum):
    """Compact market status for this representative item; snapshot-backed rows use current state, historical daily
    examples use stored representative state"""

    TRADABLE = "tradable"
    OPEN = "open"
    RESOLVED = "resolved"
    INACTIVE = "inactive"
    EXPIRED = "expired"

    __str__ = str.__str__


MarketStatus1OrStr: TypeAlias = Annotated[MarketStatus1 | str, open_enum_validator(MarketStatus1)]
