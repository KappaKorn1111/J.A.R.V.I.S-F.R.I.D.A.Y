"""Typed read-only status response."""

from typing import Literal, TypedDict

from jarvis_friday import __version__


class StatusPayload(TypedDict):
    service: Literal["jarvis-friday"]
    phase: Literal["foundation"]
    version: str


def get_status() -> StatusPayload:
    return {"service": "jarvis-friday", "phase": "foundation", "version": __version__}
