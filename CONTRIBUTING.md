# Contributing

Thank you for helping improve TrendPulse.

## Development flow

1. Create a focused branch.
2. Keep collector code isolated from the scoring engine.
3. Add or update tests for behavioral changes.
4. Run `ruff check src tests` and `pytest -q`.
5. Do not commit API keys, cookies, tokens, personal data, or proprietary provider fixtures.
6. Document new provider requirements and access assumptions.

## Provider contributions

A platform integration should implement the collector contract and map data into `ContentSignal`. Do not add code whose purpose is to bypass authentication, CAPTCHA, access controls, or platform restrictions.

## Pull requests

Explain:

- what changed;
- why it changed;
- how it was tested;
- any quota, privacy, retention, or deployment impact.
