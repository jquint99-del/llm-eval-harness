from evalharness.dataset import load_dataset
from evalharness.providers.mock import MockProvider
from evalharness.registry import build_scorer
from evalharness.runner import run_eval
import evalharness.scorers  # noqa: F401


def test_full_run_with_mock_provider():
    dataset = load_dataset("datasets/capitals.yaml")
    provider = MockProvider(responses={
        "What is the capital of France?": "Paris",
        "What is the capital of Australia?": "Canberra",
        "What is the capital of Japan?": "Kyoto",  # deliberately wrong
    })
    scorers = [build_scorer("exact_match")]
    result = run_eval(dataset, provider, scorers)
    assert len(result.records) == 3
    # 2 of 3 correct
    assert abs(result.pass_rate("exact_match") - 2 / 3) < 1e-9