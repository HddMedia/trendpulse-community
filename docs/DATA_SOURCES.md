# Data Sources and Provider Policy

TrendPulse separates the **collector interface** from the **provider implementation**. The project does not assume that all platforms expose equivalent discovery APIs.

## YouTube

v0.1 implements an official YouTube Data API collector:

1. `search.list` discovers recent candidate videos from configured queries.
2. `videos.list` retrieves snippet and statistics fields in batches of up to 50 IDs per request.
3. Each collection cycle creates metric snapshots used to calculate velocity and acceleration.

Configuration:

```env
YOUTUBE_ENABLED=true
YOUTUBE_API_KEY=
YOUTUBE_DISCOVERY_QUERIES=viral,trending,challenge,meme
YOUTUBE_REGION_CODE=GB
YOUTUBE_RESULTS_PER_QUERY=10
```

Discovery queries are intentionally configurable because broad discovery strategy will evolve independently of the collector client.

## TikTok

v0.1 contains a provider interface but no unofficial scraper. A production adapter may be implemented for an access path that the operator is entitled to use, such as an approved official research route or an appropriately licensed data provider.

Useful normalized fields include views, likes, comments, shares, description, hashtags, creator ID, and music/audio ID.

## Instagram

v0.1 leaves Instagram behind the same provider boundary. The intended role is selective confirmation of candidate concepts/hashtags rather than pretending unrestricted global discovery exists.

## Facebook

v0.1 treats Facebook as a diffusion/confirmation signal. A future provider may monitor permitted sources or use an approved broader content-access route.

## Provider implementation checklist

Before enabling a provider implementation:

- confirm the operator is authorized to use the data source;
- document rate limits and query budgets;
- document retention restrictions;
- map provider fields to `ContentSignal`;
- add contract tests and sample fixtures with synthetic or redistributable data;
- implement health checks and clear failure logging;
- never log access tokens or cookies.

## Manual seeds

`ManualSeedCollector` supports test fixtures, demos, and controlled integration work. It is not a substitute for live platform collection.
