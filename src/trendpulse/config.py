from __future__ import annotations

from functools import lru_cache

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    log_level: str = "INFO"
    database_url: str = "postgresql+asyncpg://trendpulse:change-me@localhost:5432/trendpulse"
    collect_interval_seconds: int = Field(default=300, ge=30)
    max_candidates_per_cycle: int = Field(default=100, ge=1, le=5000)

    youtube_enabled: bool = True
    youtube_api_key: str = ""
    youtube_discovery_queries: list[str] = Field(
        default_factory=lambda: ["viral", "trending", "challenge", "meme"]
    )
    youtube_region_code: str = "GB"
    youtube_results_per_query: int = Field(default=10, ge=1, le=50)

    tiktok_enabled: bool = False
    instagram_enabled: bool = False
    facebook_enabled: bool = False

    discord_enabled: bool = False
    discord_bot_token: str = ""
    discord_alert_channel_id: int | None = None
    discord_command_prefix: str = "!"

    alert_emerging_score: float = Field(default=55.0, ge=0, le=100)
    alert_breakout_score: float = Field(default=70.0, ge=0, le=100)
    alert_viral_score: float = Field(default=85.0, ge=0, le=100)

    @field_validator("youtube_discovery_queries", mode="before")
    @classmethod
    def parse_queries(cls, value: object) -> object:
        if isinstance(value, str):
            return [part.strip() for part in value.split(",") if part.strip()]
        return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
