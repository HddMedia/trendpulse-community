from __future__ import annotations

from collections import defaultdict, deque
from datetime import datetime

from trendpulse.domain import ContentFeatures, ContentSignal, SpreadFeatures


class FeatureEngine:
    def __init__(self, history_size: int = 8) -> None:
        self._history: dict[str, deque[ContentSignal]] = defaultdict(
            lambda: deque(maxlen=history_size)
        )

    @staticmethod
    def content_key(signal: ContentSignal) -> str:
        return f"{signal.platform.value}:{signal.content_id}"

    def observe(self, signal: ContentSignal) -> ContentFeatures:
        key = self.content_key(signal)
        history = self._history[key]
        previous = history[-1] if history else None
        older = history[-2] if len(history) > 1 else None

        velocity = self._velocity(previous, signal) if previous else 0.0
        previous_velocity = self._velocity(older, previous) if older and previous else 0.0
        acceleration = (
            velocity / previous_velocity
            if previous_velocity > 0
            else (1.0 if velocity == 0 else 2.0)
        )
        engagement_rate = (signal.likes + signal.comments + signal.shares) / max(signal.views, 1)

        history.append(signal)
        return ContentFeatures(
            content_key=key,
            view_velocity_per_hour=max(0.0, velocity),
            acceleration=max(0.0, acceleration),
            engagement_rate=max(0.0, engagement_rate),
            baseline_anomaly=1.0,
        )

    @staticmethod
    def _velocity(a: ContentSignal | None, b: ContentSignal | None) -> float:
        if a is None or b is None:
            return 0.0
        hours = (b.collected_at - a.collected_at).total_seconds() / 3600
        if hours <= 0:
            return 0.0
        return (b.views - a.views) / hours

    def spread_features(self, trend_key: str, signals: list[ContentSignal]) -> SpreadFeatures:
        creators = {s.creator_id or f"anon:{s.platform.value}:{s.content_id}" for s in signals}
        platforms = {s.platform for s in signals}
        tags = {tag for s in signals for tag in s.hashtags}
        creator_diversity = len(creators) / max(len(signals), 1)
        age_hours = self._age_hours(signals)
        mention_velocity = len(signals) / max(age_hours, 0.25)
        return SpreadFeatures(
            trend_key=trend_key,
            mention_velocity_per_hour=mention_velocity,
            mention_acceleration=1.0,
            creator_diversity=creator_diversity,
            platform_count=len(platforms),
            topic_expansion=max(1.0, len(tags) / max(len(signals), 1)),
        )

    @staticmethod
    def _age_hours(signals: list[ContentSignal]) -> float:
        if not signals:
            return 1.0
        times: list[datetime] = [s.published_at for s in signals]
        return max((max(times) - min(times)).total_seconds() / 3600, 0.25)
