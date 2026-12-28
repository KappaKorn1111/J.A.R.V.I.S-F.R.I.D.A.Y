"""Fail-closed boundary for dependencies without configured live adapters."""

from typing import Protocol

from app.config import DependencyName


class ReadinessProbe(Protocol):
    name: DependencyName

    async def check(self) -> bool: ...


class UnavailableProbe:
    def __init__(self, name: DependencyName) -> None:
        self.name = name

    async def check(self) -> bool:
        return False
