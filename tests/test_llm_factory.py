"""Unit tests for the LLM provider factory."""

import pytest

from src.llm.factory import build_llm
from src.llm.mock import MockLLM


def test_factory_builds_mock_llm(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "mock")
    llm = build_llm()
    assert isinstance(llm, MockLLM)
    first = llm.complete("deterministic check", "small")
    second = llm.complete("deterministic check", "small")
    assert first == second


def test_factory_rejects_unknown_provider(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "unknown")
    with pytest.raises(ValueError, match="Unknown LLM_PROVIDER"):
        build_llm()
