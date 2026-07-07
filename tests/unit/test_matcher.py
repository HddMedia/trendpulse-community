from datetime import UTC, datetime

from trendpulse.domain import ContentSignal, Platform
from trendpulse.services.matcher import TrendMatcher


def make(platform: Platform, content_id: str, tag: str) -> ContentSignal:
    return ContentSignal(
        platform=platform,
        content_id=content_id,
        creator_id=content_id,
        published_at=datetime.now(UTC),
        text=f"Trying #{tag}",
        hashtags=[tag],
    )


def test_same_hashtag_clusters_across_platforms() -> None:
    clusters = TrendMatcher().cluster(
        [make(Platform.YOUTUBE, "1", "PikaDance"), make(Platform.TIKTOK, "2", "pikadance")]
    )
    candidate, members = clusters["pikadance"]
    assert len(members) == 2
    assert candidate.platforms == {Platform.YOUTUBE, Platform.TIKTOK}
