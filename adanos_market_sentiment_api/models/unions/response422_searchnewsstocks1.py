from __future__ import annotations

from typing import TypeAlias

from ..http_validation_error import HttpValidationError, HttpValidationErrorDict
from ..invalid_search_parameters_error import InvalidSearchParametersError, InvalidSearchParametersErrorDict

Response422Searchnewsstocks1: TypeAlias = InvalidSearchParametersError | HttpValidationError

Response422Searchnewsstocks1Dict: TypeAlias = InvalidSearchParametersErrorDict | HttpValidationErrorDict
