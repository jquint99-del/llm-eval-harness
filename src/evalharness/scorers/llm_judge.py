import json
from typing import Any

from evalharness.models import ModelResponse, Score, TestCase
from evalharness.providers.base import Provider
from evalharness.registry import register_scorer
from evalharness.scorers.base import Scorer

JUDGE_TEMPLATE = """You are grading an AI response against a rubric.
Respond with ONLY a JSON object, no prose, in exactly this shape:
{{"score": <number 0.0-1.0>, "passed": <true or false>, "rationale": "<one sentence>"}}

[Question]
{input}

[Response to grade]
{response}

[Rubric]
{rubric}
"""


def _parse_judge_json(raw: str) -> dict[str, Any]:
    text = raw.strip()
    if text.startswith("```"):
        text = text.strip("`")
        text = text[text.find("{"):]
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return {"score": 0.0, "passed": False, "rationale": "Unparseable judge output."}
    try:
        result: dict[str, Any] = json.loads(text[start : end + 1])
        return result
    except json.JSONDecodeError:
        return {"score": 0.0, "passed": False, "rationale": "Invalid JSON from judge."}


@register_scorer("llm_judge")
class LLMJudge(Scorer):
    """Grades a response against a rubric using an LLM as the judge.

    Inject `judge` (any Provider) for tests; otherwise an AnthropicProvider
    is built from `judge_model`.
    """

    def __init__(
        self,
        rubric: str = "",
        judge_model: str = "claude-sonnet-4-6",
        threshold: float = 0.5,
        judge: Provider | None = None,
    ) -> None:
        self.rubric = rubric
        self.threshold = threshold
        if judge is not None:
            self.judge: Provider = judge
        else:
            from evalharness.providers.anthropic import AnthropicProvider

            self.judge = AnthropicProvider(model=judge_model, temperature=0.0)

    def score(self, case: TestCase, response: ModelResponse) -> Score:
        prompt = JUDGE_TEMPLATE.format(
            input=case.input, response=response.text, rubric=self.rubric
        )
        raw = self.judge.generate(prompt).text
        data = _parse_judge_json(raw)
        value = float(data.get("score", 0.0))
        passed = bool(data.get("passed", value >= self.threshold))
        return Score(scorer="llm_judge", value=value, passed=passed,
                     rationale=data.get("rationale"))