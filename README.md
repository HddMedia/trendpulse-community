# TrendPulse Community v0.1.0

Cross-platform trend intelligence engine that collects social signals, normalises them into a common schema, clusters related content, calculates transparent virality scores, and sends Discord alerts.

> v0.1 is a prototype foundation: YouTube collection is implemented against the official API. TikTok, Instagram, and Facebook are represented by provider-backed collector interfaces so approved data sources can be added without changing the scoring engine.

## Process flow

```text
YouTube ────────┐
TikTok ─────────┤
Instagram ──────┼────► Collector Manager
Facebook ───────┘             │
                               ▼
                        Raw Signal Store
                               │
                               ▼
                          Normalisation
                               │
                  ┌────────────┴────────────┐
                  ▼                         ▼
             Content Momentum          Spread Momentum
             views • velocity          hashtags • creators
             acceleration              topic expansion
             engagement                platform spread
                  │                         │
                  └────────────┬────────────┘
                               ▼
                          Trend Matcher
                               │
                               ▼
                         Trend Clusters
                               │
                               ▼
                         Virality Engine
                               │
                    ┌──────────┴──────────┐
                    ▼                     ▼
                PostgreSQL           Discord Bot
                                          │
                                          ▼
                                      🚨 Alerts
```

## What v0.1 includes

- Async collector architecture with pluggable platform adapters.
- Working YouTube discovery and statistics collection using official API endpoints.
- Provider-backed placeholders for TikTok, Instagram, and Facebook.
- Manual seed collector for demos and integration development.
- Common `ContentSignal` schema across platforms.
- Hashtag normalization and keyword extraction.
- Content velocity, acceleration, engagement, creator-diversity, topic-expansion, and platform-spread features.
- Deterministic trend clustering.
- Transparent weighted virality score and six trend stages.
- PostgreSQL persistence for content, metric snapshots, and trend state.
- Discord alerts plus `!trendstatus` and `!trendtop` commands.
- Docker Compose deployment.
- Unit and scenario test suite.
- GitHub Actions CI.

## Trend stages

| Score | Stage |
|---:|---|
| 0–39.99 | Watching |
| 40–54.99 | Rising |
| 55–69.99 | Emerging |
| 70–84.99 | Breakout |
| 85–94.99 | Viral |
| 95–100 | Mega Trend |

These are prototype defaults, not scientific claims. They are intentionally configurable/tunable through future backtesting.

## Quick start with Docker

Requirements: Docker Engine and Docker Compose.

```bash
git clone <your-repository-url>
cd TrendPulseBot
cp .env.example .env
```

Edit `.env` and set at least:

```env
YOUTUBE_API_KEY=your-key
DISCORD_ENABLED=true
DISCORD_BOT_TOKEN=your-token
DISCORD_ALERT_CHANNEL_ID=123456789012345678
POSTGRES_PASSWORD=replace-this
```

Then:

```bash
docker compose up -d --build
docker compose logs -f trendpulse
```

## Local development

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
pytest -q
ruff check src tests
```

Run one collection cycle:

```bash
trendpulse --once
```

Run continuously with Discord enabled:

```bash
trendpulse
```

For prefix commands such as `!trendtop`, enable the **Message Content Intent** for the bot in the Discord Developer Portal as well as in your bot configuration.

## Discord commands

```text
!trendstatus   Show bot/collector status
!trendtop      Show the five highest-scoring stored trends
```

## Platform support status

| Platform | v0.1 role | Status |
|---|---|---|
| YouTube | primary discovery + content momentum | Working official collector |
| TikTok | replication / hashtag / sound spread | Provider interface ready |
| Instagram | hashtag and Reel confirmation | Provider interface ready |
| Facebook | diffusion confirmation | Provider interface ready |

TrendPulse intentionally does not bypass access controls or ship unofficial scraping logic in v0.1. See `docs/DATA_SOURCES.md`.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Data sources and providers](docs/DATA_SOURCES.md)
- [Virality scoring](docs/SCORING.md)
- [Configuration](docs/CONFIGURATION.md)
- [Deployment](docs/DEPLOYMENT.md)
- [Testing](docs/TESTING.md)
- [Roadmap](docs/ROADMAP.md)
- [Technical references](docs/REFERENCES.md)
- [Privacy](PRIVACY.md)
- [Terms of Use](TERMS.md)
- [Security](SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## Version scope

v0.1 is intended to validate the collection → normalization → matching → scoring → alert pipeline. It does not claim to measure all global social activity and does not yet include semantic embeddings, dashboard UI, ML forecasting, or production-grade provider integrations for restricted platforms.

## License

MIT. See [LICENSE](LICENSE).
