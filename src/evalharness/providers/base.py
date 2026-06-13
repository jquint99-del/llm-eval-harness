from typing import Protocol

from evalharness.models import ModelResponse


class Provider(Protocol):
    def generate(self, prompt: str) -> ModelResponse: ...