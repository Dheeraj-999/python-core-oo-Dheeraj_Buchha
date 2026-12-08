"""Service configuration loaded from JSON with forward-compatible keys."""

import json
import logging
from dataclasses import asdict, dataclass, field, fields
from typing import Any

logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Application configuration with safe defaults."""

    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Config":
        """Build a config from a dictionary and ignore unknown keys."""
        known = {item.name for item in fields(cls)}
        unknown = sorted(set(data) - known)
        if unknown:
            # Unknown keys are logged, not fatal, so upgrades stay compatible.
            logger.warning("ignoring unknown config keys: %s", ", ".join(unknown))

        values = {key: value for key, value in data.items() if key in known}
        return cls(**values)

    def to_json(self) -> str:
        """Serialize the config to JSON using ``asdict``."""
        return json.dumps(asdict(self))
