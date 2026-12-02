from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param
from .environment import Environment


class DefaultProductionConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{defaultHost}"
    default_host: str = "www.example.com"


class DefaultProductionConfigDict(TypedDict):
    base_url: NotRequired[str]
    default_host: NotRequired[str]


class DefaultEnvironment2Config(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://{defaultHost}"
    default_host: str = "www.example.com"


class DefaultEnvironment2ConfigDict(TypedDict):
    base_url: NotRequired[str]
    default_host: NotRequired[str]


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    production: DefaultProductionConfig = Field(default_factory=DefaultProductionConfig)
    environment2: DefaultEnvironment2Config = Field(default_factory=DefaultEnvironment2Config)

    def resolve(self, environment: Environment, path: str) -> UrlTemplate:
        if environment == "production":
            production = self.production
            return UrlTemplate(
                base_url=production.base_url, path=path, variables=[param[str]("defaultHost", production.default_host)]
            )
        environment2 = self.environment2
        return UrlTemplate(
            base_url=environment2.base_url, path=path, variables=[param[str]("defaultHost", environment2.default_host)]
        )


class DefaultConfigDict(TypedDict):
    production: NotRequired[DefaultProductionConfigDict]
    environment2: NotRequired[DefaultEnvironment2ConfigDict]


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiProductionConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.adanos.com"


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiProductionConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiEnvironment2Config(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.adanos.org"


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiEnvironment2ConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    production: DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiProductionConfig = Field(
        default_factory=DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiProductionConfig
    )
    environment2: DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiEnvironment2Config = Field(
        default_factory=DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiEnvironment2Config
    )

    def resolve(self, environment: Environment, path: str) -> UrlTemplate:
        variant = self.production if environment == "production" else self.environment2
        return UrlTemplate(base_url=variant.base_url, path=path)


class DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfigDict(TypedDict):
    production: NotRequired[DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiProductionConfigDict]
    environment2: NotRequired[DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiEnvironment2ConfigDict]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_adanos_market_sentiment_api_documentation_health_check_api: (
        DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfig
    ) = Field(default_factory=DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_adanos_market_sentiment_api_documentation_health_check_api: NotRequired[
        DefaultAdanosMarketSentimentApiDocumentationHealthCheckApiConfigDict
    ]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
