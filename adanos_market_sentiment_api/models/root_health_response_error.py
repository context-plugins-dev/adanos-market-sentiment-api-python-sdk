from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.status import StatusOrStr
from .root_health_summary2 import RootHealthSummary2, RootHealthSummary2Dict


class RootHealthResponseError(SdkBaseModel):
    """Root API health status aggregated across platforms."""

    status: StatusOrStr
    """Aggregated root health status"""

    service: str = "adanos-api"
    """Root service identifier"""

    version: str
    """Service version"""

    summary: RootHealthSummary2
    """Aggregated health counts"""

    services: dict[str, Any]
    """Per-platform health payloads keyed by service identifier"""


class RootHealthResponseErrorDict(TypedDict):
    status: StatusOrStr
    service: NotRequired[str]
    version: str
    summary: RootHealthSummary2Dict
    services: dict[str, Any]
