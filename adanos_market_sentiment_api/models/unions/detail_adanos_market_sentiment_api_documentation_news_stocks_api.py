from __future__ import annotations

from typing import TypeAlias

from ..invalid_search_parameters_error_detail import (
    InvalidSearchParametersErrorDetail,
    InvalidSearchParametersErrorDetailDict,
)

DetailAdanosMarketSentimentApiDocumentationNewsStocksApi: TypeAlias = InvalidSearchParametersErrorDetail | str
"""Structured search-parameter error or normalized-query validation message"""

DetailAdanosMarketSentimentApiDocumentationNewsStocksApiDict: TypeAlias = InvalidSearchParametersErrorDetailDict | str
