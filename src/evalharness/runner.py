from evalharness.models import EvalRecord, RunResult, TestCase
from evalharness.providers.base import Provider
from evalharness.scorers.base import Scorer


def run_eval(
    dataset: list[TestCase],
    provider: Provider,
    scorers: list[Scorer],
) -> RunResult:
    records: list[EvalRecord] = []
    for case in dataset:
        response = provider.generate(case.input)
        scores = [scorer.score(case, response) for scorer in scorers]
        records.append(EvalRecord(test_case=case, response=response, scores=scores))
    return RunResult(records=records)