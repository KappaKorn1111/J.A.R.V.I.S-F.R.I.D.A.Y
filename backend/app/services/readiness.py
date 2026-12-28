"""Evaluate every declared required dependency with a bounded deadline."""

import asyncio
import json
import logging
from collections.abc import Sequence

from app.adapters.readiness import ReadinessProbe, UnavailableProbe
from app.config import Settings
from app.domain.models import DependencyStatus, ReadinessResponse

LOGGER = logging.getLogger("jarvis_friday.readiness")


class ReadinessService:
    def __init__(self, settings: Settings, probes: Sequence[ReadinessProbe] | None = None) -> None:
        self.settings = settings
        self.probes = (
            tuple(probes)
            if probes is not None
            else tuple(UnavailableProbe(name) for name in settings.required_dependencies)
        )
        if tuple(probe.name for probe in self.probes) != settings.required_dependencies:
            raise ValueError("Readiness probes must match required dependencies in order")

    async def check(self) -> ReadinessResponse:
        states: list[DependencyStatus] = []
        for probe in self.probes:
            try:
                healthy = await asyncio.wait_for(
                    probe.check(), timeout=self.settings.readiness_timeout_seconds
                )
            except Exception:  # Timeout and adapter failures must both fail closed.
                LOGGER.warning(json.dumps({"event": "readiness_probe_failed", "name": probe.name}))
                healthy = False
            states.append(
                DependencyStatus(name=probe.name, status="ready" if healthy else "unavailable")
            )
        return ReadinessResponse(
            status="ready" if all(state.status == "ready" for state in states) else "not_ready",
            dependencies=states,
        )
