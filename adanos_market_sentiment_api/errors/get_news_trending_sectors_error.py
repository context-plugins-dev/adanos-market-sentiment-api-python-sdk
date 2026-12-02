from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse
from ..models.historical_limit_error import HistoricalLimitError
from ..models.rate_limit_error import RateLimitError
from ..models.unions.response422_getnewstrendingsectors1 import Response422Getnewstrendingsectors1

GetNewsTrendingSectorsErrorBody: TypeAlias = (
    ErrorResponse | HistoricalLimitError | Any | Response422Getnewstrendingsectors1 | RateLimitError | RawError
)


@dataclass(frozen=True, slots=True)
class _GetNewsTrendingSectorsError:
    def map(self, status_code: int, content: bytes) -> GetNewsTrendingSectorsErrorBody:
        match status_code:
            case 401 | 503 | 504:
                return decode_json[ErrorResponse](content)
            case 403:
                return decode_json[HistoricalLimitError](content)
            case 404:
                return decode_json[Any](content)
            case 422:
                return decode_json[Response422Getnewstrendingsectors1](content)
            case 429:
                return decode_json[RateLimitError](content)
            case _:
                return RawError(status_code, content)


get_news_trending_sectors_error_mapper: Final[
    ErrorMapper[GetNewsTrendingSectorsErrorBody]
] = _GetNewsTrendingSectorsError()
