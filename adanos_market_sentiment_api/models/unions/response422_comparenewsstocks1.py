from __future__ import annotations

from typing import TypeAlias

from ..http_validation_error import HttpValidationError, HttpValidationErrorDict
from ..invalid_period_error import InvalidPeriodError, InvalidPeriodErrorDict

Response422Comparenewsstocks1: TypeAlias = InvalidPeriodError | HttpValidationError

Response422Comparenewsstocks1Dict: TypeAlias = InvalidPeriodErrorDict | HttpValidationErrorDict
