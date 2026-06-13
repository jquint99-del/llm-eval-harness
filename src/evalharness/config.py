from pathlib import Path

import yaml

from evalharness.providers.base import Provider
from evalharness.providers.mock import MockProvider
from evalharness.registry import build_scorer
from evalharness.scorers.base import Scorer


def build_provider(cfg: dict) -> Provider:
    name = cfg.get("name", "mock")
    if name == "mock":
        return MockProvider(
            responses=cfg.get("responses", {}),
            default=cfg.get("default", "MOCK"),
        )
    if name == "anthropic":
        from evalharness.providers.anthropic import AnthropicProvider

        return AnthropicProvider(
            model=cfg.get("model", "claude-sonnet-4-6"),
            temperature=cfg.get("temperature", 0.0),
        )
    raise ValueError(f"Unknown provider: {name}")


def load_config(path: str | Path) -> tuple[dict, Provider, list[Scorer]]:
    cfg = yaml.safe_load(Path(path).read_text())
    provider = build_provider(cfg.get("provider", {}))
    scorers: list[Scorer] = []
    for entry in cfg.get("scorers", []):
        entry = dict(entry)
        name = entry.pop("name")
        scorers.append(build_scorer(name, **entry))
    return cfg, provider, scorers