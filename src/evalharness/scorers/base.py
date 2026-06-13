from abc import ABC, abstractmethod

from evalharness.models import ModelResponse, Score, TestCase


class Scorer(ABC):
    name: str = "base"

    @abstractmethod
    def score(self, case: TestCase, response: ModelResponse) -> Score: ...