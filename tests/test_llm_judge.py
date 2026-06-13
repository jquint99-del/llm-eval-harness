from evalharness.models import ModelResponse, TestCase
from evalharness.providers.mock import MockProvider
from evalharness.registry import build_scorer
import evalharness.scorers  # noqa: F401


def test_llm_judge_parses_clean_json():
    judge = MockProvider(default='{"score": 0.9, "passed": true, "rationale": "Correct."}')
    scorer = build_scorer("llm_judge", rubric="Award full marks if correct.", judge=judge)
    out = scorer.score(TestCase(id="t", input="q", expected="Paris"),
                       ModelResponse(text="Paris"))
    assert out.passed and out.value == 0.9 and out.rationale == "Correct."


def test_llm_judge_handles_fenced_json():
    judge = MockProvider(default='```json\n{"score": 0.0, "passed": false}\n```')
    scorer = build_scorer("llm_judge", judge=judge)
    out = scorer.score(TestCase(id="t", input="q"), ModelResponse(text="wrong"))
    assert not out.passed and out.value == 0.0


def test_llm_judge_survives_garbage_output():
    judge = MockProvider(default="I think it's pretty good honestly")
    scorer = build_scorer("llm_judge", judge=judge)
    out = scorer.score(TestCase(id="t", input="q"), ModelResponse(text="x"))
    assert not out.passed  # fails safe, doesn't crash