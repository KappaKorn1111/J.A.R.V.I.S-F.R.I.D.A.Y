"""Typed configuration. Environment files are documentation, not auto-loaded secrets."""

from typing import Literal, Self
from urllib.parse import urlsplit

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

DependencyName = Literal["postgres", "redis"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="APP_", extra="ignore", frozen=True, populate_by_name=True
    )

    environment: Literal["development", "test", "production"] = Field(
        default="development", validation_alias="APP_ENV"
    )
    host: str = "127.0.0.1"
    port: int = 8001
    cors_origins: tuple[str, ...] = ()
    required_dependencies: tuple[DependencyName, ...] = ()
    readiness_timeout_seconds: float = Field(default=2.0, gt=0, le=10)

    @field_validator("cors_origins")
    @classmethod
    def validate_origins(cls, origins: tuple[str, ...]) -> tuple[str, ...]:
        for origin in origins:
            parsed = urlsplit(origin)
            if (
                origin == "*"
                or parsed.scheme not in {"http", "https"}
                or not parsed.hostname
                or parsed.username
                or parsed.password
                or parsed.path
                or parsed.query
                or parsed.fragment
                or origin.endswith("/")
            ):
                raise ValueError("CORS origins must be exact http(s) origins")
        if len(set(origins)) != len(origins):
            raise ValueError("Duplicate CORS origins")
        return origins

    @model_validator(mode="after")
    def enforce_safe_environment(self) -> Self:
        if self.environment == "production":
            raise ValueError(
                "Production is disabled until authentication and policy controls exist"
            )
        if self.host not in {"127.0.0.1", "::1"}:
            raise ValueError("API must bind to loopback in this foundation")
        if not 0 <= self.port <= 65535 or (self.port == 0 and self.environment != "test"):
            raise ValueError("Invalid API port")
        if len(set(self.required_dependencies)) != len(self.required_dependencies):
            raise ValueError("Duplicate required dependency")
        return self

    @property
    def allowed_origins(self) -> tuple[str, ...]:
        if self.cors_origins:
            return self.cors_origins
        if self.environment == "development":
            return ("http://127.0.0.1:5173", "http://localhost:5173")
        return ()
