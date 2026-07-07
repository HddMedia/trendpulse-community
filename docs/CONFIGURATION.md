# Configuration

TrendPulse reads environment variables through Pydantic Settings. Copy `.env.example` to `.env` for local use.

## Core

| Variable | Default | Purpose |
|---|---|---|
| `APP_ENV` | `development` | Environment label |
| `LOG_LEVEL` | `INFO` | Python logging level |
| `DATABASE_URL` | PostgreSQL example | SQLAlchemy async connection URL |
| `COLLECT_INTERVAL_SECONDS` | `300` | Seconds between cycles; minimum 30 |
| `MAX_CANDIDATES_PER_CYCLE` | `100` | Future scheduling budget guardrail |

## YouTube

| Variable | Purpose |
|---|---|
| `YOUTUBE_ENABLED` | Enable official collector |
| `YOUTUBE_API_KEY` | API key |
| `YOUTUBE_DISCOVERY_QUERIES` | Comma-separated candidate queries |
| `YOUTUBE_REGION_CODE` | Region hint for discovery |
| `YOUTUBE_RESULTS_PER_QUERY` | Results per discovery query, max 50 |

## Discord

| Variable | Purpose |
|---|---|
| `DISCORD_ENABLED` | Enable continuous Discord bot mode |
| `DISCORD_BOT_TOKEN` | Bot token; keep secret |
| `DISCORD_ALERT_CHANNEL_ID` | Numeric alert channel ID |
| `DISCORD_COMMAND_PREFIX` | Command prefix, default `!` |

## Alert thresholds

The environment includes `ALERT_EMERGING_SCORE`, `ALERT_BREAKOUT_SCORE`, and `ALERT_VIRAL_SCORE`. In v0.1 the bot uses the emerging threshold as the minimum alert score; later versions will support different channels/escalation policies per threshold.
