import re

from evalharness.models import ModelResponse, Score, TestCase
from evalharness.registry import register_scorer
from evalharness.scorers.base import Scorer


def _norm(text: str) -> str:
    return text.strip().lower()


@register_scorer("exact_match")
class ExactMatch(Scorer):
    def score(self, case: TestCase, response: ModelResponse) -> Score:
        ok = _norm(response.text) == _norm(case.expected or "")
        return Score(scorer="exact_match", value=float(ok), passed=ok)


@register_scorer("contains")
class Contains(Scorer):
    def score(self, case: TestCase, response: ModelResponse) -> Score:
        ok = _norm(case.expected or "") in _norm(response.text)
        return Score(scorer="contains", value=float(ok), passed=ok)


@register_scorer("regex_match")
class RegexMatch(Scorer):
    def __init__(self, pattern: str = "") -> None:
        self.pattern = pattern

    def score(self, case: TestCase, response: ModelResponse) -> Score:
        pattern = self.pattern or (case.expected or "")
        ok = re.search(pattern, response.text) is not None
        return Score(scorer="regex_match", value=float(ok), passed=ok)