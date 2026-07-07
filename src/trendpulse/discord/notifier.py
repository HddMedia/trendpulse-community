from __future__ import annotations

import logging

import discord

from trendpulse.domain import TrendResult

logger = logging.getLogger(__name__)


class DiscordNotifier:
    def __init__(self, client: discord.Client, channel_id: int) -> None:
        self.client = client
        self.channel_id = channel_id

    async def send_trend_alert(self, result: TrendResult) -> None:
        channel = self.client.get_channel(self.channel_id)
        if channel is None or not isinstance(channel, discord.abc.Messageable):
            logger.warning("Discord alert channel %s is unavailable", self.channel_id)
            return

        platforms = (
            ", ".join(sorted(p.value.title() for p in result.candidate.platforms)) or "Unknown"
        )
        stage_name = result.score.stage.value.replace("_", " ").title()
        title = f"🚨 {stage_name}: {result.candidate.canonical_name}"
        embed = discord.Embed(
            title=title,
            description=f"Virality score: **{result.score.final_score:.1f}/100**",
        )
        embed.add_field(name="Platforms", value=platforms, inline=False)
        embed.add_field(name="Content momentum", value=f"{result.score.content_momentum:.1f}")
        embed.add_field(name="Spread momentum", value=f"{result.score.spread_momentum:.1f}")
        embed.add_field(name="Creator diversity", value=f"{result.score.creator_diversity:.1f}")
        if result.strongest_content and result.strongest_content.canonical_url:
            embed.add_field(
                name="Strongest content", value=result.strongest_content.canonical_url, inline=False
            )
        await channel.send(embed=embed)
