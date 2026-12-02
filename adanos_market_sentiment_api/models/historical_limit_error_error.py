from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .historical_limit_error_detail2 import HistoricalLimitErrorDetail2, HistoricalLimitErrorDetail2Dict


class HistoricalLimitErrorError(SdkBaseModel):
    """Error response for historical data limit exceeded (HTTP 403)."""

    detail: HistoricalLimitErrorDetail2
    """Structured error details"""


class HistoricalLimitErrorErrorDict(TypedDict):
    detail: HistoricalLimitErrorDetail2Dict
