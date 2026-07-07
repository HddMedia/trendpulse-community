from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class Platform(StrEnum):
    YOUTUBE = "youtube"
    TIKTOK = "tiktok"
    INSTAGRAM = "instagram"
    FACEBOOK = "facebook"
    MANUAL = "manual"


class TrendStage(StrEnum):
    WATCHING = "watching"
    RISING = "rising"
    EMERGING = "emerging"
    BREAKOUT = "breakout"
    VIRAL = "viral"
    MEGA_TREND = "mega_trend"


class ContentSignal(BaseModel):
    platform: Platform
    content_id: str
    creator_id: str | None = None
    creator_name: str | None = None
    published_at: datetime
    collected_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    text: str = ""
    canonical_url: str | None = None
    views: int = 0
    likes: int = 0
    comments: int = 0
    shares: int = 0
    hashtags: list[str] = Field(default_factory=list)
    entities: list[str] = Field(default_factory=list)
    audio_id: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ContentFeatures(BaseModel):
    content_key: str
    view_velocity_per_hour: float = 0.0
    acceleration: float = 1.0
    engagement_rate: float = 0.0
    baseline_anomaly: float = 1.0


class SpreadFeatures(BaseModel):
    trend_key: str
    mention_velocity_per_hour: float = 0.0
    mention_acceleration: float = 1.0
    creator_diversity: float = 0.0
    platform_count: int = 1
    topic_expansion: float = 1.0


class TrendCandidate(BaseModel):
    key: str
    canonical_name: str
    aliases: list[str] = Field(default_factory=list)
    hashtags: list[str] = Field(default_factory=list)
    entities: list[str] = Field(default_factory=list)
    platforms: set[Platform] = Field(default_factory=set)
    content_ids: list[str] = Field(default_factory=list)
    first_seen_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    last_seen_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ScoreBreakdown(BaseModel):
    content_momentum: float
    spread_momentum: float
    creator_diversity: float
    engagement_quality: float
    cross_platform_confirmation: float
    final_score: float
    stage: TrendStage


class TrendResult(BaseModel):
    candidate: TrendCandidate
    score: ScoreBreakdown
    strongest_content: ContentSignal | None = None
