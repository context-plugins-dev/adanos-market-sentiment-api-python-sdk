from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rate_limit_error_detail2 import RateLimitErrorDetail2, RateLimitErrorDetail2Dict


class RateLimitErrorError(SdkBaseModel):
    """Error response for rate-limit exceeded responses."""

    detail: RateLimitErrorDetail2
    """Structured rate-limit details"""


class RateLimitErrorErrorDict(TypedDict):
    detail: RateLimitErrorDetail2Dict
