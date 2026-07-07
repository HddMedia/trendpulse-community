from __future__ import annotations

from trendpulse.collectors.base import BaseCollector
from trendpulse.domain import ContentSignal, Platform


class ProviderBackedCollector(BaseCollector):
    """Safe placeholder for platforms that require an approved provider/access path."""

    def __init__(self, platform: Platform, enabled: bool = False) -> None:
        self.platform = platform
        self.enabled = enabled

    async def collect(self) -> list[ContentSignal]:
        # v0.1 intentionally does not scrape or bypass platform controls.
        return []

    async def healthcheck(self) -> bool:
        return self.enabled
