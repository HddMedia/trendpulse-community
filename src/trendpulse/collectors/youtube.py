from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

import aiohttp

from trendpulse.collectors.base import BaseCollector, CollectorError
from trendpulse.config import Settings
from trendpulse.domain import ContentSignal, Platform
from trendpulse.services.normalizer import extract_hashtags


class YouTubeCollector(BaseCollector):
    platform = Platform.YOUTUBE
    _base_url = "https://www.googleapis.com/youtube/v3"

    def __init__(self, settings: Settings, session: aiohttp.ClientSession) -> None:
        self.settings = settings
        self.session = session

    async def collect(self) -> list[ContentSignal]:
        if not self.settings.youtube_api_key:
            return []

        video_ids: list[str] = []
        published_after = (datetime.now(UTC) - timedelta(days=2)).isoformat().replace("+00:00", "Z")

        for query in self.settings.youtube_discovery_queries:
            params = {
                "part": "snippet",
                "type": "video",
                "order": "date",
                "q": query,
                "maxResults": self.settings.youtube_results_per_query,
                "regionCode": self.settings.youtube_region_code,
                "publishedAfter": published_after,
                "key": self.settings.youtube_api_key,
            }
            payload = await self._get_json("/search", params)
            for item in payload.get("items", []):
                video_id = item.get("id", {}).get("videoId")
                if video_id:
                    video_ids.append(video_id)

        deduped_ids = list(dict.fromkeys(video_ids))
        if not deduped_ids:
            return []

        signals: list[ContentSignal] = []
        for start in range(0, len(deduped_ids), 50):
            chunk = deduped_ids[start : start + 50]
            params = {
                "part": "snippet,statistics",
                "id": ",".join(chunk),
                "key": self.settings.youtube_api_key,
            }
            payload = await self._get_json("/videos", params)
            for item in payload.get("items", []):
                snippet = item.get("snippet", {})
                stats = item.get("statistics", {})
                text = f"{snippet.get('title', '')}\n{snippet.get('description', '')}"
                published_at = datetime.fromisoformat(snippet["publishedAt"].replace("Z", "+00:00"))
                video_id = item["id"]
                signals.append(
                    ContentSignal(
                        platform=Platform.YOUTUBE,
                        content_id=video_id,
                        creator_id=snippet.get("channelId"),
                        creator_name=snippet.get("channelTitle"),
                        published_at=published_at,
                        text=text,
                        canonical_url=f"https://www.youtube.com/watch?v={video_id}",
                        views=int(stats.get("viewCount", 0)),
                        likes=int(stats.get("likeCount", 0)),
                        comments=int(stats.get("commentCount", 0)),
                        hashtags=extract_hashtags(text),
                        metadata={"discovery": "search.list"},
                    )
                )
        return signals

    async def _get_json(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        timeout = aiohttp.ClientTimeout(total=20)
        async with self.session.get(
            self._base_url + path, params=params, timeout=timeout
        ) as response:
            if response.status >= 400:
                body = await response.text()
                raise CollectorError(f"YouTube API {response.status}: {body[:300]}")
            data: dict[str, Any] = await response.json()
            return data

    async def healthcheck(self) -> bool:
        return bool(self.settings.youtube_api_key)
