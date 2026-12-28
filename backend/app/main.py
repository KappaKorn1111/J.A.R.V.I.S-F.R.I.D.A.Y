"""Application factory and explicit service composition."""

from collections.abc import Sequence

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException

from app.adapters.readiness import ReadinessProbe
from app.api.errors import http_error, internal_error, validation_error
from app.api.routes import router
from app.config import Settings
from app.observability.middleware import CorrelationMiddleware
from app.services.health import HealthService
from app.services.readiness import ReadinessService


def create_app(
    settings: Settings | None = None, probes: Sequence[ReadinessProbe] | None = None
) -> FastAPI:
    resolved = settings if settings is not None else Settings()
    app = FastAPI(
        title="J.A.R.V.I.S. API foundation",
        version="0.1.0",
        docs_url=None,
        redoc_url=None,
        openapi_url="/api/v1/openapi.json",
    )
    app.state.health_service = HealthService()
    app.state.readiness_service = ReadinessService(resolved, probes)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(resolved.allowed_origins),
        allow_methods=["GET"],
        allow_headers=["X-Request-ID"],
        allow_credentials=False,
    )
    app.add_middleware(CorrelationMiddleware)
    app.add_exception_handler(RequestValidationError, validation_error)
    app.add_exception_handler(HTTPException, http_error)
    app.add_exception_handler(Exception, internal_error)
    app.include_router(router)
    return app
