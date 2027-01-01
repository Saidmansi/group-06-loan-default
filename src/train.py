"""Run the whole pipeline: python -m src.train  (from the repository root).

Order: logging -> load -> clean -> validate -> features -> split
       -> build -> fit -> evaluate -> log the metrics.

main() only reads the file; run_pipeline() does the work from a dictionary, so
that tests can call it with their own settings.
"""
import logging

from src.config import load_config
from src.log_setup import setup_logging

logger = logging.getLogger(__name__)


def run_pipeline(config: dict) -> dict:
    """TODO: call the functions of the other modules in order and return the metrics."""
    setup_logging(config["logging"]["level"], config["logging"]["file"])
    logger.info("Pipeline started")
    raise NotImplementedError("Write the pipeline here (Step 2; tutorial, Section 5)")


def main(config_path: str = "config.toml") -> dict:
    return run_pipeline(load_config(config_path))


if __name__ == "__main__":
    main()
