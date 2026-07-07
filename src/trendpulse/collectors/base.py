from __future__ import annotations

from abc import ABC, abstractmethod

from trendpulse.domain import ContentSignal, Platform


class CollectorError(RuntimeError):
    """Raised when a collector cannot complete a collection cycle."""


class BaseCollector(ABC):
    platform: Platform

    @abstractmethod
    async def collect(self) -> list[ContentSignal]:
        """Collect candidate content signals from a platform/provider."""
        raise NotImplementedError

    async def healthcheck(self) -> bool:
        return True
