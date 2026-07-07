# Testing

Install development dependencies:

```bash
pip install -e ".[dev]"
```

Run:

```bash
pytest -q
ruff check src tests
```

## Current test groups

### Unit tests

- hashtag normalization;
- keyword extraction;
- view velocity and acceleration;
- cross-platform hashtag clustering;
- score-stage boundaries;
- effect of cross-platform confirmation.

### Scenario tests

- organic three-platform breakout;
- single-platform low-diversity spam suppression;
- complete collector → matcher → scorer pipeline.

## Tests to add with each provider

Every real provider adapter should add:

1. response mapping tests using safe fixture data;
2. pagination tests;
3. rate-limit response tests;
4. expired credential behavior;
5. malformed/missing metric handling;
6. duplicate-content behavior;
7. health-check behavior.

Live credential tests should not run in public CI.
