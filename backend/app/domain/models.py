"""Response models intentionally reveal no dependency configuration or credentials."""

from typing import Literal

from pydantic import BaseModel

from app.config import DependencyName


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    service: Literal["jarvis-friday"] = "jarvis-friday"
    version: str


class DependencyStatus(BaseModel):
    name: DependencyName
    status: Literal["ready", "unavailable"]


class ReadinessResponse(BaseModel):
    status: Literal["ready", "not_ready"]
    dependencies: list[DependencyStatus]


class ErrorDetail(BaseModel):
    code: str
    message: str
    request_id: str


class ErrorEnvelope(BaseModel):
    error: ErrorDetail
