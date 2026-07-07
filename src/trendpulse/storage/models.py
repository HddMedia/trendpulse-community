from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    JSON,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class ContentRecord(Base):
    __tablename__ = "content"
    __table_args__ = (
        UniqueConstraint("platform", "platform_content_id", name="uq_content_platform_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    platform: Mapped[str] = mapped_column(String(32), index=True)
    platform_content_id: Mapped[str] = mapped_column(String(255))
    creator_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    creator_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    published_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    text: Mapped[str] = mapped_column(Text, default="")
    canonical_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    hashtags: Mapped[list[str]] = mapped_column(JSON, default=list)
    entities: Mapped[list[str]] = mapped_column(JSON, default=list)
    audio_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    source_metadata: Mapped[dict[str, object]] = mapped_column(JSON, default=dict)

    snapshots: Mapped[list[SnapshotRecord]] = relationship(
        back_populates="content", cascade="all, delete-orphan"
    )


class SnapshotRecord(Base):
    __tablename__ = "content_snapshots"
    __table_args__ = (Index("ix_snapshot_content_collected", "content_id", "collected_at"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    content_id: Mapped[int] = mapped_column(
        ForeignKey("content.id", ondelete="CASCADE"), index=True
    )
    collected_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    views: Mapped[int] = mapped_column(Integer, default=0)
    likes: Mapped[int] = mapped_column(Integer, default=0)
    comments: Mapped[int] = mapped_column(Integer, default=0)
    shares: Mapped[int] = mapped_column(Integer, default=0)

    content: Mapped[ContentRecord] = relationship(back_populates="snapshots")


class TrendRecord(Base):
    __tablename__ = "trends"

    key: Mapped[str] = mapped_column(String(255), primary_key=True)
    canonical_name: Mapped[str] = mapped_column(String(255))
    score: Mapped[float] = mapped_column(Float, index=True)
    stage: Mapped[str] = mapped_column(String(32), index=True)
    platforms: Mapped[list[str]] = mapped_column(JSON, default=list)
    hashtags: Mapped[list[str]] = mapped_column(JSON, default=list)
    aliases: Mapped[list[str]] = mapped_column(JSON, default=list)
    content_ids: Mapped[list[str]] = mapped_column(JSON, default=list)
    breakdown: Mapped[dict[str, object]] = mapped_column(JSON, default=dict)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
