from __future__ import annotations

from collections import defaultdict
from datetime import UTC, datetime

from trendpulse.domain import ContentSignal, TrendCandidate
from trendpulse.services.normalizer import extract_keywords, normalize_hashtag


class TrendMatcher:
    """Deterministic v0.1 matcher. Later versions can add embeddings without changing callers."""

    def cluster(
        self, signals: list[ContentSignal]
    ) -> dict[str, tuple[TrendCandidate, list[ContentSignal]]]:
        buckets: dict[str, list[ContentSignal]] = defaultdict(list)
        labels: dict[str, str] = {}

        for signal in signals:
            keys = [normalize_hashtag(tag) for tag in signal.hashtags if normalize_hashtag(tag)]
            if not keys:
                keys = extract_keywords(signal.text, limit=3)
            if not keys:
                keys = [f"content-{signal.platform.value}-{signal.content_id}"]
            primary = keys[0]
            buckets[primary].append(signal)
            labels.setdefault(primary, primary.replace("-", " ").title())

        now = datetime.now(UTC)
        output: dict[str, tuple[TrendCandidate, list[ContentSignal]]] = {}
        for key, members in buckets.items():
            hashtags = sorted({tag for signal in members for tag in signal.hashtags})
            entities = sorted({entity for signal in members for entity in signal.entities})
            candidate = TrendCandidate(
                key=key,
                canonical_name=labels[key],
                aliases=hashtags,
                hashtags=hashtags,
                entities=entities,
                platforms={signal.platform for signal in members},
                content_ids=[f"{signal.platform.value}:{signal.content_id}" for signal in members],
                first_seen_at=min((signal.published_at for signal in members), default=now),
                last_seen_at=max((signal.collected_at for signal in members), default=now),
            )
            output[key] = (candidate, members)
        return output
