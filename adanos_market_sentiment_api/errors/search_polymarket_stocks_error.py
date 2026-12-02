from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_searchpolymarketstocks1 import Response422Searchpolymarketstocks1

SearchPolymarketStocksErrorBody: TypeAlias = (
    ErrorResponse | Response422Searchpolymarketstocks1 | RateLimitError | RawError
)


@dataclass(frozen=True, slots=True)
class _SearchPolymarketStocksError:
    def map(self, status_code: int, content: bytes) -> SearchPolymarketStocksErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 422:
                return decode_json[Response422Searchpolymarketstocks1](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


search_polymarket_stocks_error_mapper: Final[
    ErrorMapper[SearchPolymarketStocksErrorBody]
] = _SearchPolymarketStocksError()
