from datetime import UTC, datetime

from trendpulse.collectors.manual import ManualSeedCollector
from trendpulse.domain import ContentSignal, Platform
from trendpulse.services.pipeline import TrendPipeline
from trendpulse.storage.repository import InMemoryRepository


def make(platform: Platform, content_id: str, creator: str, views: int) -> ContentSignal:
    return ContentSignal(
        platform=platform,
        content_id=content_id,
        creator_id=creator,
        published_at=datetime.now(UTC),
        text="#PikaDance challenge",
        hashtags=["pikadance"],
        views=views,
        likes=int(views * 0.1),
        comments=int(views * 0.01),
    )


async def test_pipeline_clusters_and_scores_multiple_platforms() -> None:
    collector = ManualSeedCollector(
        [
            make(Platform.YOUTUBE, "yt1", "a", 100_000),
            make(Platform.TIKTOK, "tt1", "b", 200_000),
            make(Platform.INSTAGRAM, "ig1", "c", 80_000),
        ]
    )
    repository = InMemoryRepository()
    results = await TrendPipeline([collector], repository).run_cycle()
    assert len(results) == 1
    assert results[0].candidate.key == "pikadance"
    assert len(results[0].candidate.platforms) == 3
