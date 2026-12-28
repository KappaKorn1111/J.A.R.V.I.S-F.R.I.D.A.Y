"""Read-only service health."""

from app.domain.models import HealthResponse
from jarvis_friday.status import get_status


class HealthService:
    def read(self) -> HealthResponse:
        return HealthResponse(version=get_status()["version"])
