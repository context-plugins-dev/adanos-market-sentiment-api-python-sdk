from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unsupported_asset_error_detail2 import UnsupportedAssetErrorDetail2, UnsupportedAssetErrorDetail2Dict


class UnsupportedAssetErrorError(SdkBaseModel):
    """Error response for unsupported v1 stock/crypto asset requests."""

    detail: UnsupportedAssetErrorDetail2
    """Structured unsupported asset details"""


class UnsupportedAssetErrorErrorDict(TypedDict):
    detail: UnsupportedAssetErrorDetail2Dict
