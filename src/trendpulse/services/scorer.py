from __future__ import annotations

import math

from trendpulse.domain import ContentFeatures, ScoreBreakdown, SpreadFeatures, TrendStage


def _scale_log(value: float, reference: float) -> float:
    if value <= 0:
        return 0.0
    return min(100.0, 100.0 * math.log1p(value) / math.log1p(reference))


def stage_for(score: float) -> TrendStage:
    if score >= 95:
        return TrendStage.MEGA_TREND
    if score >= 85:
        return TrendStage.VIRAL
    if score >= 70:
        return TrendStage.BREAKOUT
    if score >= 55:
        return TrendStage.EMERGING
    if score >= 40:
        return TrendStage.RISING
    return TrendStage.WATCHING


class ViralityScorer:
    """Transparent v0.1 weighted score. Inputs remain inspectable for tuning/backtesting."""

    def score(
        self,
        content_features: list[ContentFeatures],
        spread: SpreadFeatures,
    ) -> ScoreBreakdown:
        max_velocity = max((f.view_velocity_per_hour for f in content_features), default=0.0)
        max_acceleration = max((f.acceleration for f in content_features), default=1.0)
        avg_engagement = (
            sum(f.engagement_rate for f in content_features) / len(content_features)
            if content_features
            else 0.0
        )

        content_momentum = 0.65 * _scale_log(max_velocity, 1_000_000) + 0.35 * min(
            100.0, max_acceleration * 20.0
        )
        spread_momentum = 0.7 * _scale_log(spread.mention_velocity_per_hour, 10_000) + 0.3 * min(
            100.0, spread.topic_expansion * 25.0
        )
        creator_diversity = min(100.0, spread.creator_diversity * 100.0)
        engagement_quality = min(100.0, avg_engagement * 1_000.0)
        cross_platform = min(100.0, max(0, spread.platform_count - 1) * 40.0)

        final_score = (
            0.30 * content_momentum
            + 0.25 * spread_momentum
            + 0.15 * creator_diversity
            + 0.10 * engagement_quality
            + 0.20 * cross_platform
        )
        final_score = round(min(100.0, max(0.0, final_score)), 2)
        return ScoreBreakdown(
            content_momentum=round(content_momentum, 2),
            spread_momentum=round(spread_momentum, 2),
            creator_diversity=round(creator_diversity, 2),
            engagement_quality=round(engagement_quality, 2),
            cross_platform_confirmation=round(cross_platform, 2),
            final_score=final_score,
            stage=stage_for(final_score),
        )
