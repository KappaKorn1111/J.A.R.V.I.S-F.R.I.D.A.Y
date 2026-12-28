"""One sanitized error envelope for validation, HTTP and unexpected failures."""

import json
import logging
from http import HTTPStatus

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.domain.models import ErrorDetail, ErrorEnvelope

LOGGER = logging.getLogger("jarvis_friday.api")


def error_response(request: Request, status: int, code: str, message: str) -> JSONResponse:
    request_id = getattr(request.state, "request_id", "unassigned")
    envelope = ErrorEnvelope(error=ErrorDetail(code=code, message=message, request_id=request_id))
    return JSONResponse(status_code=status, content=envelope.model_dump())


async def validation_error(request: Request, _exc: Exception) -> JSONResponse:
    return error_response(request, 422, "validation_error", "Invalid request")


async def http_error(request: Request, exc: Exception) -> JSONResponse:
    if not isinstance(exc, HTTPException):
        return error_response(request, 500, "internal_error", "Internal server error")
    try:
        phrase = HTTPStatus(exc.status_code).phrase
    except ValueError:
        phrase = "HTTP error"
    return error_response(request, exc.status_code, "http_error", phrase)


async def internal_error(request: Request, exc: Exception) -> JSONResponse:
    LOGGER.error(
        json.dumps(
            {
                "event": "internal_error",
                "request_id": getattr(request.state, "request_id", "unassigned"),
                "type": type(exc).__name__,
            }
        )
    )
    return error_response(request, 500, "internal_error", "Internal server error")
