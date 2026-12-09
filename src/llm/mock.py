"""Deterministic zero-dependency mock LLM provider for tests and offline demos."""

import hashlib
import time
from typing import ClassVar, Literal

from src.llm.base import BaseLLM


class MockLLM(BaseLLM):
    """Deterministic mock LLM using hashlib.md5 and simulated tier latency."""

    _CANNED: ClassVar[dict[tuple[str, str], str]] = {
        ("how much is 12 * 7?", "small"): "12 * 7 = 84.",
        (
            "question: how much is 12 * 7?\nresult: 84\nformulate a concise answer.",
            "small",
        ): "12 * 7 = 84.",
    }

    def complete(self, prompt: str, tier: Literal["small", "large"]) -> str:
        """Return a deterministic canned or hashed response after simulated latency."""
        time.sleep(0.05 if tier == "small" else 0.4)
        key = (prompt.strip().lower(), tier)
        if key in self._CANNED:
            return self._CANNED[key]
        # Use hashlib.md5 rather than built-in hash(), which varies across processes.
        digest = int(hashlib.md5(prompt.encode("utf-8")).hexdigest(), 16) % 10000
        return f"[mock-{tier}] {digest}"
