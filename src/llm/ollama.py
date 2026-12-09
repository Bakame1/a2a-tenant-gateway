# NOTE: Not tested by the author, who does not have Ollama installed. Kept for the "sovereignty" demonstration in ADR-004.
"""Local Ollama LLM provider for sovereign deployments (see ADR-004)."""

import os
from typing import Literal

import ollama

from src.llm.base import BaseLLM


class OllamaLLM(BaseLLM):
    """Ollama provider communicating with a local Ollama server."""

    def __init__(self) -> None:
        host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        self._client = ollama.Client(host=host)
        self._models: dict[str, str] = {
            "small": os.getenv("OLLAMA_SMALL_MODEL", "phi3:mini"),
            "large": os.getenv("OLLAMA_LARGE_MODEL", "llama3.1:8b"),
        }

    def complete(self, prompt: str, tier: Literal["small", "large"]) -> str:
        """Generate a completion via POST /api/generate on the local Ollama daemon."""
        model_name = self._models[tier]
        resp = self._client.generate(model=model_name, prompt=prompt)
        return str(resp["response"])
