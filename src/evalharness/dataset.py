import json
from pathlib import Path

import yaml

from evalharness.models import TestCase


def load_dataset(path: str | Path) -> list[TestCase]:
    p = Path(path)
    text = p.read_text()
    if p.suffix in {".yaml", ".yml"}:
        raw = yaml.safe_load(text)
    elif p.suffix == ".jsonl":
        raw = [json.loads(line) for line in text.splitlines() if line.strip()]
    elif p.suffix == ".json":
        raw = json.loads(text)
    else:
        raise ValueError(f"Unsupported dataset format: {p.suffix}")
    return [TestCase(**item) for item in raw]