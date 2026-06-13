from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from evalharness.scorers.base import Scorer

_SCORERS: dict[str, type[Scorer]] = {}


def register_scorer(name: str) -> Callable[[type[Scorer]], type[Scorer]]:
    def wrap(cls: type[Scorer]) -> type[Scorer]:
        cls.name = name
        _SCORERS[name] = cls
        return cls
    return wrap


def build_scorer(name: str, **kwargs) -> Scorer:
    if name not in _SCORERS:
        raise KeyError(f"Unknown scorer '{name}'. Available: {sorted(_SCORERS)}")
    return _SCORERS[name](**kwargs)


def available_scorers() -> list[str]:
    return sorted(_SCORERS)