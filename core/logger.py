"""
M6r Observability Core
Structured, rotation-capable logging.
"""

import sys

from loguru import logger


def setup_logger():
    # Remove default handler
    logger.remove()

    # Standard output handler (JSON for structured log processing)
    logger.add(sys.stdout, format="{time} {level} {message}", level="INFO", serialize=True)

    # File handler with rotation and retention (Audit trail)
    logger.add(
        "logs/system.log", rotation="100 MB", retention="1 month", level="DEBUG", compression="zip"
    )

    return logger


m6r_logger = setup_logger()
