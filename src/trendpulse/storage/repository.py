from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from trendpulse.domain import ContentSignal, TrendResult
from trendpulse.storage.models import ContentRecord, SnapshotRecord, TrendRecord


class Repository(ABC):
    @abstractmethod
    async def save_signals(self, signals: list[ContentSignal]) -> None:
        raise NotImplementedError

    @abstractmethod
    async def save_trend_result(self, result: TrendResult) -> None:
        raise NotImplementedError

    @abstractmethod
    async def top_trends(self, limit: int = 10) -> list[dict[str, object]]:
        raise NotImplementedError


class InMemoryRepository(Repository):
    def __init__(self) -> None:
        self.signals: list[ContentSignal] = []
        self.trends: dict[str, TrendResult] = {}

    async def save_signals(self, signals: list[ContentSignal]) -> None:
        self.signals.extend(signals)

    async def save_trend_result(self, result: TrendResult) -> None:
        self.trends[result.candidate.key] = result

    async def top_trends(self, limit: int = 10) -> list[dict[str, object]]:
        rows = sorted(self.trends.values(), key=lambda x: x.score.final_score, reverse=True)[:limit]
        return [
            {
                "key": row.candidate.key,
                "name": row.candidate.canonical_name,
                "score": row.score.final_score,
                "stage": row.score.stage.value,
            }
            for row in rows
        ]


class SQLAlchemyRepository(Repository):
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self.session_factory = session_factory

    async def save_signals(self, signals: list[ContentSignal]) -> None:
        async with self.session_factory() as session:
            for signal in signals:
                stmt = select(ContentRecord).where(
                    ContentRecord.platform == signal.platform.value,
                    ContentRecord.platform_content_id == signal.content_id,
                )
                record = await session.scalar(stmt)
                if record is None:
                    record = ContentRecord(
                        platform=signal.platform.value,
                        platform_content_id=signal.content_id,
                        creator_id=signal.creator_id,
                        creator_name=signal.creator_name,
                        published_at=signal.published_at,
                        first_seen_at=signal.collected_at,
                        last_seen_at=signal.collected_at,
                        text=signal.text,
                        canonical_url=signal.canonical_url,
                        hashtags=signal.hashtags,
                        entities=signal.entities,
                        audio_id=signal.audio_id,
                        source_metadata=signal.metadata,
                    )
                    session.add(record)
                    await session.flush()
                else:
                    record.last_seen_at = signal.collected_at
                    record.hashtags = signal.hashtags
                    record.entities = signal.entities
                    record.source_metadata = signal.metadata

                session.add(
                    SnapshotRecord(
                        content_id=record.id,
                        collected_at=signal.collected_at,
                        views=signal.views,
                        likes=signal.likes,
                        comments=signal.comments,
                        shares=signal.shares,
                    )
                )
            await session.commit()

    async def save_trend_result(self, result: TrendResult) -> None:
        async with self.session_factory() as session:
            record = await session.get(TrendRecord, result.candidate.key)
            payload = {
                "content_momentum": result.score.content_momentum,
                "spread_momentum": result.score.spread_momentum,
                "creator_diversity": result.score.creator_diversity,
                "engagement_quality": result.score.engagement_quality,
                "cross_platform_confirmation": result.score.cross_platform_confirmation,
            }
            if record is None:
                record = TrendRecord(
                    key=result.candidate.key,
                    canonical_name=result.candidate.canonical_name,
                    score=result.score.final_score,
                    stage=result.score.stage.value,
                    platforms=sorted(platform.value for platform in result.candidate.platforms),
                    hashtags=result.candidate.hashtags,
                    aliases=result.candidate.aliases,
                    content_ids=result.candidate.content_ids,
                    breakdown=payload,
                    first_seen_at=result.candidate.first_seen_at,
                    last_seen_at=result.candidate.last_seen_at,
                    updated_at=datetime.now(UTC),
                )
                session.add(record)
            else:
                record.score = result.score.final_score
                record.stage = result.score.stage.value
                record.platforms = sorted(platform.value for platform in result.candidate.platforms)
                record.hashtags = result.candidate.hashtags
                record.aliases = result.candidate.aliases
                record.content_ids = result.candidate.content_ids
                record.breakdown = payload
                record.last_seen_at = result.candidate.last_seen_at
                record.updated_at = datetime.now(UTC)
            await session.commit()

    async def top_trends(self, limit: int = 10) -> list[dict[str, object]]:
        async with self.session_factory() as session:
            stmt = select(TrendRecord).order_by(TrendRecord.score.desc()).limit(limit)
            records = (await session.scalars(stmt)).all()
            return [
                {"key": row.key, "name": row.canonical_name, "score": row.score, "stage": row.stage}
                for row in records
            ]
