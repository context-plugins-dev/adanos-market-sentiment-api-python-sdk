from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invalid_period_error_detail1 import InvalidPeriodErrorDetail1, InvalidPeriodErrorDetail1Dict


class Response422Getnewstrendingsectors(SdkBaseModel):
    detail: Optional[InvalidPeriodErrorDetail1] = UNSET
    """Structured error details"""


class Response422GetnewstrendingsectorsDict(TypedDict):
    detail: NotRequired[InvalidPeriodErrorDetail1Dict]
