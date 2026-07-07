# Architecture

## Design principles

1. **Collectors are interchangeable.** The analytical core must not depend on a specific API or provider.
2. **Raw content is normalized before analysis.** Platform-specific field names do not leak into the scoring engine.
3. **Virality is movement, not popularity.** Velocity, acceleration, diversity, and cross-platform spread matter more than raw totals.
4. **Failure is isolated.** One collector failing must not stop other collectors or the Discord output path.
5. **Scores are explainable.** v0.1 uses transparent weighted features suitable for tuning and backtesting.

## End-to-end flow

```text
Platform APIs / Approved Providers / Manual Seeds
                     │
                     ▼
                Collectors
                     │
                     ▼
              ContentSignal model
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
    Snapshot storage       Normalisation
                                │
                                ▼
                         Feature extraction
                                │
                  ┌─────────────┴─────────────┐
                  ▼                           ▼
          Content momentum              Spread momentum
                  │                           │
                  └─────────────┬─────────────┘
                                ▼
                           Trend Matcher
                                │
                                ▼
                          Trend Candidate
                                │
                                ▼
                          Virality Scorer
                                │
                    ┌───────────┴───────────┐
                    ▼                       ▼
                PostgreSQL              Discord
```

## Components

### Collector layer

All collectors implement `BaseCollector.collect() -> list[ContentSignal]`.

v0.1 includes:

- `YouTubeCollector`: official API discovery and statistics.
- `ManualSeedCollector`: deterministic demos/tests and provider integration development.
- `ProviderBackedCollector`: explicit placeholder for approved TikTok/Instagram/Facebook access paths.

### Domain model

`ContentSignal` is the boundary between acquisition and analysis. It contains:

- platform/content/creator identifiers;
- publication and collection timestamps;
- text and canonical URL;
- views, likes, comments, and shares;
- hashtags, entities, audio IDs;
- platform-specific metadata stored as an opaque dictionary.

### Feature engine

`FeatureEngine` calculates:

- view velocity per hour;
- acceleration compared with previous velocity;
- engagement rate;
- creator diversity;
- platform count;
- mention velocity;
- topic-expansion proxy.

The first observation of a content item cannot have measured velocity. Later snapshots produce velocity and acceleration.

### Trend matcher

v0.1 uses deterministic hashtag-first matching, then keyword fallback. It is intentionally simple and testable. Future semantic matching can replace or augment it without changing collector contracts.

### Virality engine

The score is composed from content momentum, spread momentum, creator diversity, engagement quality, and cross-platform confirmation. See `SCORING.md`.

### Storage

PostgreSQL stores:

- canonical content records;
- metric snapshots over time;
- latest trend-cluster state and score breakdown.

This separation is essential because acceleration requires historical snapshots rather than only current totals.

## Failure modes

Collectors are gathered concurrently with exception isolation. A failed platform logs a warning while successful platform data continues through the pipeline.

Future versions should add per-collector circuit breakers, provider quotas, health state, and adaptive polling schedules.
