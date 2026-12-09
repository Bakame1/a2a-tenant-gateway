"""Factory for constructing the configured BaseLLM implementation (see ADR-004)."""

import os

from src.llm.base import BaseLLM


def build_llm(provider: str | None = None) -> BaseLLM:
    """Instantiate an LLM provider based on LLM_PROVIDER (mock | gemini | ollama)."""
    selected = (provider if provider is not None else os.getenv("LLM_PROVIDER", "mock")).lower()
    if selected == "mock":
        from src.llm.mock import MockLLM

        return MockLLM()
    if selected == "gemini":
        from src.llm.gemini import GeminiLLM

        return GeminiLLM()
    if selected == "ollama":
        from src.llm.ollama import OllamaLLM

        return OllamaLLM()
    raise ValueError(f"Unknown LLM_PROVIDER: {selected}")
