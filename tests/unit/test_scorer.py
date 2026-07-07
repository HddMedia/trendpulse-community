from trendpulse.domain import ContentFeatures, SpreadFeatures, TrendStage
from trendpulse.services.scorer import ViralityScorer, stage_for


def test_stage_boundaries() -> None:
    assert stage_for(39.9) == TrendStage.WATCHING
    assert stage_for(55) == TrendStage.EMERGING
    assert stage_for(85) == TrendStage.VIRAL
    assert stage_for(95) == TrendStage.MEGA_TREND


def test_cross_platform_confirmation_increases_score() -> None:
    content = [
        ContentFeatures(
            content_key="x", view_velocity_per_hour=50_000, acceleration=3, engagement_rate=0.1
        )
    ]
    scorer = ViralityScorer()
    one = scorer.score(
        content,
        SpreadFeatures(
            trend_key="x", creator_diversity=0.8, platform_count=1, mention_velocity_per_hour=100
        ),
    )
    three = scorer.score(
        content,
        SpreadFeatures(
            trend_key="x", creator_diversity=0.8, platform_count=3, mention_velocity_per_hour=100
        ),
    )
    assert three.final_score > one.final_score
