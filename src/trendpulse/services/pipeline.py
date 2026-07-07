from __future__ import annotations

import asyncio
import logging

from trendpulse.collectors import BaseCollector
from trendpulse.domain import ContentSignal, TrendResult
from trendpulse.services.feature_engine import FeatureEngine
from trendpulse.services.matcher import TrendMatcher
from trendpulse.services.scorer import ViralityScorer
from trendpulse.storage.repository import Repository

logger = logging.getLogger(__name__)


class TrendPipeline:
    def __init__(
        self,
        collectors: list[BaseCollector],
        repository: Repository,
        feature_engine: FeatureEngine | None = None,
        matcher: TrendMatcher | None = None,
        scorer: ViralityScorer | None = None,
    ) -> None:
        self.collectors = collectors
        self.repository = repository
        self.feature_engine = feature_engine or FeatureEngine()
        self.matcher = matcher or TrendMatcher()
        self.scorer = scorer or ViralityScorer()

    async def run_cycle(self) -> list[TrendResult]:
        batches = await asyncio.gather(
            *(collector.collect() for collector in self.collectors), return_exceptions=True
        )
        signals: list[ContentSignal] = []
        for collector, batch in zip(self.collectors, batches, strict=True):
            if isinstance(batch, Exception):
                logger.warning("collector failed platform=%s error=%s", collector.platform, batch)
                continue
            signals.extend(batch)

        if not signals:
            return []

        await self.repository.save_signals(signals)
        content_features = {
            self.feature_engine.content_key(signal): self.feature_engine.observe(signal)
            for signal in signals
        }

        results: list[TrendResult] = []
        for key, (candidate, members) in self.matcher.cluster(signals).items():
            spread = self.feature_engine.spread_features(key, members)
            features = [
                content_features[self.feature_engine.content_key(member)] for member in members
            ]
            score = self.scorer.score(features, spread)
            strongest = max(members, key=lambda item: item.views, default=None)
            result = TrendResult(candidate=candidate, score=score, strongest_content=strongest)
            results.append(result)
            await self.repository.save_trend_result(result)

        return sorted(results, key=lambda item: item.score.final_score, reverse=True)
