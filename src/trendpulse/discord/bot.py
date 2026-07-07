from __future__ import annotations

import asyncio
import logging

import discord
from discord.ext import commands

from trendpulse.config import Settings
from trendpulse.discord.notifier import DiscordNotifier
from trendpulse.services.pipeline import TrendPipeline
from trendpulse.storage.repository import Repository

logger = logging.getLogger(__name__)


class TrendPulseBot(commands.Bot):
    def __init__(self, settings: Settings, pipeline: TrendPipeline, repository: Repository) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix=settings.discord_command_prefix, intents=intents)
        self.settings = settings
        self.pipeline = pipeline
        self.repository = repository
        if settings.discord_alert_channel_id is None:
            raise ValueError("DISCORD_ALERT_CHANNEL_ID is required when Discord is enabled")
        self.notifier = DiscordNotifier(self, settings.discord_alert_channel_id)
        self.worker_task: asyncio.Task[None] | None = None

        @self.command(name="trendstatus")
        async def trendstatus(ctx: commands.Context[commands.Bot]) -> None:
            await ctx.send(
                f"TrendPulse v0.1 is online. Collectors: {len(self.pipeline.collectors)}"
            )

        @self.command(name="trendtop")
        async def trendtop(ctx: commands.Context[commands.Bot]) -> None:
            rows = await self.repository.top_trends(limit=5)
            if not rows:
                await ctx.send("No trends scored yet.")
                return
            lines = [
                f"{idx}. {row['name']} — {row['score']:.1f} ({row['stage']})"
                for idx, row in enumerate(rows, 1)
            ]
            await ctx.send("**Top trends**\n" + "\n".join(lines))

    async def setup_hook(self) -> None:
        self.worker_task = asyncio.create_task(
            self._collection_loop(), name="trendpulse-collector-loop"
        )

    async def close(self) -> None:
        if self.worker_task:
            self.worker_task.cancel()
        await super().close()

    async def _collection_loop(self) -> None:
        await self.wait_until_ready()
        while not self.is_closed():
            try:
                results = await self.pipeline.run_cycle()
                for result in results:
                    if result.score.final_score >= self.settings.alert_emerging_score:
                        await self.notifier.send_trend_alert(result)
            except asyncio.CancelledError:
                raise
            except Exception:
                logger.exception("Trend collection cycle failed")
            await asyncio.sleep(self.settings.collect_interval_seconds)
