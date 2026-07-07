from __future__ import annotations

import argparse
import asyncio

from trendpulse.app import configure_logging, run
from trendpulse.config import get_settings


def main() -> None:
    parser = argparse.ArgumentParser(description="TrendPulse cross-platform trend intelligence bot")
    parser.add_argument(
        "--once", action="store_true", help="Run one collection/scoring cycle and exit"
    )
    args = parser.parse_args()
    settings = get_settings()
    configure_logging(settings.log_level)
    asyncio.run(run(settings, once=args.once))


if __name__ == "__main__":
    main()
