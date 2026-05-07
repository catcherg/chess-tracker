"""Logging configuration.

Phase 9 will add a Sentry handler here. For now we log to stdout in a format
that DigitalOcean's log aggregator and CI both render cleanly.
"""

import logging
import sys

from app.config import settings


def setup_logging() -> None:
    """Configure root logger. Idempotent — safe to call multiple times."""
    level = logging.DEBUG if settings.debug else logging.INFO

    # Clear existing handlers so re-init in tests doesn't duplicate output
    root = logging.getLogger()
    for handler in list(root.handlers):
        root.removeHandler(handler)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )

    root.addHandler(handler)
    root.setLevel(level)

    # SQLAlchemy is chatty at INFO when echo=True; quiet it.
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
