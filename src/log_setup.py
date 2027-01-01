"""Set up logging once, at the start of the program (given, you may extend it).

In every other module use:
    import logging
    logger = logging.getLogger(__name__)
    logger.info("Loaded %d rows", len(df))
"""
import logging
from pathlib import Path


def setup_logging(level: str = "INFO", log_file: str | None = None) -> None:
    """Send log messages to the terminal and, if log_file is given, to a file."""
    handlers = [logging.StreamHandler()]
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file, encoding="utf-8"))
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=handlers,
        force=True,
    )
