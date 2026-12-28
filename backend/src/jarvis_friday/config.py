"""Validated local development configuration."""

from dataclasses import dataclass
from os import environ


@dataclass(frozen=True)
class Settings:
    environment: str
    host: str
    port: int


def load_settings(values: dict[str, str] | None = None) -> Settings:
    source = environ if values is None else values
    environment = source.get("APP_ENV", "development")
    if environment not in {"development", "test", "production"}:
        raise ValueError("APP_ENV must be development, test, or production")
    if environment == "production":
        raise ValueError("Production serving is not implemented")
    host = source.get("APP_HOST", "127.0.0.1")
    if host not in {"127.0.0.1", "::1"}:
        raise ValueError("The development server must bind to loopback")
    port = int(source.get("APP_PORT", "8000"))
    if not 0 <= port <= 65535 or (port == 0 and environment != "test"):
        raise ValueError("APP_PORT is invalid for this environment")
    return Settings(environment, host, port)
