from __future__ import annotations

from collections.abc import Iterable

from trendpulse.collectors.base import BaseCollector
from trendpulse.domain import ContentSignal, Platform


class ManualSeedCollector(BaseCollector):
    """In-memory seed collector used for demos, tests, and provider integration work."""

    platform = Platform.MANUAL

    def __init__(self, signals: Iterable[ContentSignal] = ()) -> None:
        self._signals = list(signals)

    def add(self, signal: ContentSignal) -> None:
        self._signals.append(signal)

    async def collect(self) -> list[ContentSignal]:
        signals = list(self._signals)
        self._signals.clear()
        return signals
