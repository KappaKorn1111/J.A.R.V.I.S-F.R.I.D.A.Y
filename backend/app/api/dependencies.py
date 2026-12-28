"""Request-scoped dependency access; services are supplied by the factory."""

from typing import cast

from fastapi import Request

from app.services.health import HealthService
from app.services.readiness import ReadinessService


def get_health_service(request: Request) -> HealthService:
    return cast(HealthService, request.app.state.health_service)


def get_readiness_service(request: Request) -> ReadinessService:
    return cast(ReadinessService, request.app.state.readiness_service)
