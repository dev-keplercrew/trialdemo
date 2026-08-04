"""Configuration loader with sane defaults for trialdemo."""

import json
import os

DEFAULTS = {
    "app_name": "trialdemo",
    "env": "development",
    "log_level": "INFO",
    "port": 8080,
}


def load_config(path=None):
    """Load config from a JSON file, falling back to DEFAULTS for any missing keys."""
    config = dict(DEFAULTS)

    if path is None:
        path = os.environ.get("TRIALDEMO_CONFIG_PATH", "config.json")

    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8") as f:
            overrides = json.load(f)
        config.update(overrides)

    return config
