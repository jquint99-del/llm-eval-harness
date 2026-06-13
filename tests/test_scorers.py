from evalharness.models import ModelResponse, TestCase
from evalharness.registry import build_scorer
import evalharness.scorers  # noqa: F401


def _case(expected: str) -> TestCase:
    return TestCase(id="t1", input="q", expected=expected)


def test_exact_match_passes_case_insensitively():
    s = build_scorer("exact_match")
    out = s.score(_case("Paris"), ModelResponse(text="  paris "))
    assert out.passed and out.value == 1.0


def test_exact_match_fails_on_mismatch():
    s = build_scorer("exact_match")
    out = s.score(_case("Paris"), ModelResponse(text="London"))
    assert not out.passed and out.value == 0.0


def test_contains_matches_substring():
    s = build_scorer("contains")
    out = s.score(_case("Paris"), ModelResponse(text="The capital is Paris."))
    assert out.passed


def test_regex_match_uses_pattern_arg():
    s = build_scorer("regex_match", pattern=r"\d{4}")
    assert s.score(_case(""), ModelResponse(text="year 2026")).passed
    assert not s.score(_case(""), ModelResponse(text="no digits")).passed