from datetime import UTC, datetime, timedelta

from trendpulse.domain import ContentSignal, Platform
from trendpulse.services.feature_engine import FeatureEngine


def signal(views: int, at: datetime) -> ContentSignal:
    return ContentSignal(
        platform=Platform.YOUTUBE,
        content_id="abc",
        creator_id="creator",
        published_at=at - timedelta(hours=1),
        collected_at=at,
        views=views,
        likes=100,
    )


def test_velocity_and_acceleration() -> None:
    engine = FeatureEngine()
    start = datetime(2026, 7, 7, 10, 0, tzinfo=UTC)
    engine.observe(signal(1_000, start))
    second = engine.observe(signal(2_000, start + timedelta(hours=1)))
    third = engine.observe(signal(5_000, start + timedelta(hours=2)))

    assert second.view_velocity_per_hour == 1_000
    assert third.view_velocity_per_hour == 3_000
    assert third.acceleration == 3.0
