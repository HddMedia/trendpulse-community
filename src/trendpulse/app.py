from __future__ import annotations

import logging

import aiohttp

from trendpulse.collectors import build_collectors
from trendpulse.config import Settings
from trendpulse.discord import TrendPulseBot
from trendpulse.services import TrendPipeline
from trendpulse.storage import SQLAlchemyRepository, create_database, initialize_database

logger = logging.getLogger(__name__)


async def run(settings: Settings, once: bool = False) -> None:
    engine, session_factory = create_database(settings.database_url)
    await initialize_database(engine)
    repository = SQLAlchemyRepository(session_factory)

    async with aiohttp.ClientSession() as session:
        collectors = build_collectors(settings, session)
        pipeline = TrendPipeline(collectors, repository)

        if once or not settings.discord_enabled:
            results = await pipeline.run_cycle()
            for result in results[:10]:
                logger.info(
                    "trend=%s score=%.2f stage=%s platforms=%s",
                    result.candidate.canonical_name,
                    result.score.final_score,
                    result.score.stage.value,
                    sorted(p.value for p in result.candidate.platforms),
                )
            await engine.dispose()
            return

        if not settings.discord_bot_token:
            raise ValueError("DISCORD_BOT_TOKEN is required when Discord is enabled")
        bot = TrendPulseBot(settings, pipeline, repository)
        try:
            await bot.start(settings.discord_bot_token)
        finally:
            await engine.dispose()


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
