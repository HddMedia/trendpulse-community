from trendpulse.domain import ContentFeatures, SpreadFeatures
from trendpulse.services.scorer import ViralityScorer


def test_single_platform_low_diversity_spam_is_suppressed() -> None:
    features = [
        ContentFeatures(
            content_key="x", view_velocity_per_hour=5_000, acceleration=5, engagement_rate=0.003
        )
    ]
    spread = SpreadFeatures(
        trend_key="spam",
        mention_velocity_per_hour=4_000,
        mention_acceleration=5,
        creator_diversity=0.03,
        platform_count=1,
        topic_expansion=1,
    )
    result = ViralityScorer().score(features, spread)
    assert result.final_score < 55
