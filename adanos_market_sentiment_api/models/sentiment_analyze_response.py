from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sentiment_label import SentimentLabelOrStr
from .sentiment_components2 import SentimentComponents2, SentimentComponents2Dict


class SentimentAnalyzeResponse(SdkBaseModel):
    """Direct text sentiment analysis response."""

    text: str
    """Normalized input text that was analyzed"""

    sentiment_score: float
    """-1.0 bearish to +1.0 bullish"""

    sentiment_label: SentimentLabelOrStr
    """Adanos three-class sentiment label, matching top_mentions payloads"""

    components: SentimentComponents2
    """Whitelisted finance sentiment engine components"""


class SentimentAnalyzeResponseDict(TypedDict):
    text: str
    sentiment_score: float
    sentiment_label: SentimentLabelOrStr
    components: SentimentComponents2Dict
