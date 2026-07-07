# Virality Scoring

v0.1 deliberately uses a transparent heuristic score. The score is a prototype for backtesting, not a universal scientific measure of virality.

## Inputs

### Content momentum

Derived from:

- strongest observed view velocity;
- strongest observed acceleration.

### Spread momentum

Derived from:

- mention velocity within the trend cluster;
- topic/hashtag expansion proxy.

### Creator diversity

```text
unique creators / content items
```

Low diversity suppresses campaigns dominated by a small number of accounts.

### Engagement quality

v0.1 uses:

```text
(likes + comments + shares) / max(views, 1)
```

The score clips extreme values. Platform-specific engagement calibration is a roadmap item.

### Cross-platform confirmation

More independently observed platforms increase confidence that a concept is spreading beyond a single platform.

## Weighted score

```text
Final Score =
    30% Content Momentum
  + 25% Spread Momentum
  + 15% Creator Diversity
  + 10% Engagement Quality
  + 20% Cross-Platform Confirmation
```

Each component is normalized to 0–100 before weighting.

## Stages

```text
0–39.99    Watching
40–54.99   Rising
55–69.99   Emerging
70–84.99   Breakout
85–94.99   Viral
95–100     Mega Trend
```

## Known v0.1 limitations

- creator baseline anomaly is present in the domain model but not yet learned from historical channel/creator performance;
- mention acceleration requires multi-cycle cluster history and is not fully implemented;
- keyword fallback is lexical rather than semantic;
- platform metrics are not yet calibrated for differences in platform behavior;
- stage thresholds require backtesting against labelled historical events.

These limitations are intentional and documented rather than hidden behind an unjustified prediction claim.
