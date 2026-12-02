from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RootHealthSummary2(SdkBaseModel):
    """Aggregated health counts"""

    total: int
    """Number of platform health checks"""

    healthy: int
    """Number of checks that reported healthy"""

    unhealthy: int
    """Number of checks that reported unhealthy or timed out"""

    unhealthy_services: list[str]
    """Service identifiers that reported unhealthy or timed out"""


class RootHealthSummary2Dict(TypedDict):
    total: int
    healthy: int
    unhealthy: int
    unhealthy_services: list[str]
