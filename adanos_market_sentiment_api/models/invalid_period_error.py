from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .invalid_period_error_detail1 import InvalidPeriodErrorDetail1, InvalidPeriodErrorDetail1Dict


class InvalidPeriodError(SdkBaseModel):
    """Error response for invalid period requests (HTTP 422)."""

    detail: InvalidPeriodErrorDetail1
    """Structured error details"""


class InvalidPeriodErrorDict(TypedDict):
    detail: InvalidPeriodErrorDetail1Dict
