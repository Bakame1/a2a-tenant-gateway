"""Abstract base interface for all LLM providers (see ADR-004)."""

from abc import ABC, abstractmethod
from typing import Literal


class BaseLLM(ABC):
    """Minimal synchronous completion interface shared across LLM providers."""

    @abstractmethod
    def complete(self, prompt: str, tier: Literal["small", "large"]) -> str:
        """Generate a completion for the given prompt at the requested tier."""
        ...
