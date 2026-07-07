from __future__ import annotations

import aiohttp

from trendpulse.collectors.base import BaseCollector
from trendpulse.collectors.provider_stub import ProviderBackedCollector
from trendpulse.collectors.youtube import YouTubeCollector
from trendpulse.config import Settings
from trendpulse.domain import Platform


def build_collectors(settings: Settings, session: aiohttp.ClientSession) -> list[BaseCollector]:
    collectors: list[BaseCollector] = []
    if settings.youtube_enabled:
        collectors.append(YouTubeCollector(settings, session))
    if settings.tiktok_enabled:
        collectors.append(ProviderBackedCollector(Platform.TIKTOK, enabled=True))
    if settings.instagram_enabled:
        collectors.append(ProviderBackedCollector(Platform.INSTAGRAM, enabled=True))
    if settings.facebook_enabled:
        collectors.append(ProviderBackedCollector(Platform.FACEBOOK, enabled=True))
    return collectors
