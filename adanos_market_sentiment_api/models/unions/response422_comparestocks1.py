from __future__ import annotations

from typing import TypeAlias

from ..http_validation_error import HttpValidationError, HttpValidationErrorDict
from ..invalid_period_error import InvalidPeriodError, InvalidPeriodErrorDict

Response422Comparestocks1: TypeAlias = InvalidPeriodError | HttpValidationError

Response422Comparestocks1Dict: TypeAlias = InvalidPeriodErrorDict | HttpValidationErrorDict
