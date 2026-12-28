"""Small HTTP translations; domain decisions remain in services."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Response

from app.api.dependencies import get_health_service, get_readiness_service
from app.domain.models import HealthResponse, ReadinessResponse
from app.services.health import HealthService
from app.services.readiness import ReadinessService

router = APIRouter(prefix="/api/v1", tags=["system"])


@router.get("/health", response_model=HealthResponse)
async def health(
    service: Annotated[HealthService, Depends(get_health_service)],
    view: Literal["summary"] = "summary",
) -> HealthResponse:
    return service.read()


@router.get(
    "/readiness", response_model=ReadinessResponse, responses={503: {"model": ReadinessResponse}}
)
async def readiness(
    response: Response, service: Annotated[ReadinessService, Depends(get_readiness_service)]
) -> ReadinessResponse:
    result = await service.check()
    if result.status == "not_ready":
        response.status_code = 503
    return result
