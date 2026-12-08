"""Run the application configuration loader sample."""

import json
import logging
from dataclasses import replace

from .config import Config

__all__ = ["Config", "main"]


def main() -> None:
    """Load config with an unknown key and copy it with one changed field."""
    # Format log lines as "WARNING: message" for the sample output.
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")

    text = '{"host": "prod.db", "port": 5432, "extra": 1}'
    config = Config.from_dict(json.loads(text))

    print(config)
    print(replace(config, debug=True).debug)


if __name__ == "__main__":
    main()
