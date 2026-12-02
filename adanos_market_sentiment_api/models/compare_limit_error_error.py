from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .compare_limit_error_detail1 import CompareLimitErrorDetail1, CompareLimitErrorDetail1Dict


class CompareLimitErrorError(SdkBaseModel):
    """Error response for compare item-count violations (HTTP 400)."""

    detail: CompareLimitErrorDetail1
    """Structured error details"""


class CompareLimitErrorErrorDict(TypedDict):
    detail: CompareLimitErrorDetail1Dict
