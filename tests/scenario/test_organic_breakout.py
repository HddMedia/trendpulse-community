from trendpulse.domain import ContentFeatures, SpreadFeatures
from trendpulse.services.scorer import ViralityScorer


def test_organic_cross_platform_breakout_scores_high() -> None:
    features = [
        ContentFeatures(
            content_key="yt:1",
            view_velocity_per_hour=300_000,
            acceleration=4.2,
            engagement_rate=0.12,
        ),
        ContentFeatures(
            content_key="tt:2",
            view_velocity_per_hour=180_000,
            acceleration=3.5,
            engagement_rate=0.18,
        ),
        ContentFeatures(
            content_key="ig:3",
            view_velocity_per_hour=60_000,
            acceleration=2.8,
            engagement_rate=0.14,
        ),
    ]
    spread = SpreadFeatures(
        trend_key="pikadance",
        mention_velocity_per_hour=2_000,
        mention_acceleration=4.0,
        creator_diversity=0.82,
        platform_count=3,
        topic_expansion=4.0,
    )
    result = ViralityScorer().score(features, spread)
    assert result.final_score >= 70
