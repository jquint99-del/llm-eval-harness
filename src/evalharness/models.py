from pydantic import BaseModel, Field


class TestCase(BaseModel):
    __test__ = False  # stop pytest collecting this as a test class
    id: str
    input: str
    expected: str | None = None
    metadata: dict = Field(default_factory=dict)


class ModelResponse(BaseModel):
    text: str
    raw: dict = Field(default_factory=dict)
    latency_ms: float | None = None


class Score(BaseModel):
    scorer: str
    value: float          # normalized 0.0-1.0
    passed: bool
    rationale: str | None = None


class EvalRecord(BaseModel):
    test_case: TestCase
    response: ModelResponse
    scores: list[Score]


class RunResult(BaseModel):
    records: list[EvalRecord]

    def scorer_names(self) -> list[str]:
        names: list[str] = []
        for record in self.records:
            for score in record.scores:
                if score.scorer not in names:
                    names.append(score.scorer)
        return names

    def pass_rate(self, scorer: str) -> float:
        flags = [s.passed for r in self.records for s in r.scores if s.scorer == scorer]
        return sum(flags) / len(flags) if flags else 0.0

    def mean_score(self, scorer: str) -> float:
        vals = [s.value for r in self.records for s in r.scores if s.scorer == scorer]
        return sum(vals) / len(vals) if vals else 0.0