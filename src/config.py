"""Read the settings from config.toml (given, you may extend it)."""
import sys
from pathlib import Path

if sys.version_info >= (3, 11):
    import tomllib
else:  # Python 3.10: the same library under another name
    import tomli as tomllib


def load_config(path: str = "config.toml") -> dict:
    """Return the settings in the TOML file as a dictionary of dictionaries.

    Example: load_config()["split"]["test_size"] -> 0.2
    Raises FileNotFoundError with a clear message if the file is missing.
    """
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path.resolve()}")
    with config_path.open("rb") as f:
        return tomllib.load(f)
