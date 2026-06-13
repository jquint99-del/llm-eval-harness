from evalharness.models import ModelResponse


class MockProvider:
    """A deterministic provider for tests and no-API-key demos."""

    def __init__(self, responses: dict[str, str] | None = None, default: str = "MOCK") -> None:
        self.responses = responses or {}
        self.default = default

    def generate(self, prompt: str) -> ModelResponse:
        return ModelResponse(text=self.responses.get(prompt, self.default))