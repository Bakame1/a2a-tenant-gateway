"""Unit tests for deterministic agent and LLM tier routing."""

from src.common.models import Tenant
from src.orchestrator.router import route


def test_math_short_routes_to_calculator_small(tenant_a: Tenant) -> None:
    decision = route("How much is 12 * 7?", tenant_a)
    assert decision.agent == "calculator"
    assert decision.model_tier == "small"
    assert decision.reason == "math_pattern | short_question"


def test_math_long_routes_to_calculator_large(tenant_a: Tenant) -> None:
    question = "Compute 12 * 7 " + ("with detailed explanation " * 10)
    assert len(question) > 200
    decision = route(question, tenant_a)
    assert decision.agent == "calculator"
    assert decision.model_tier == "large"
    assert decision.reason == "math_pattern | long_question"


def test_docs_short_routes_to_docs_small(tenant_a: Tenant) -> None:
    decision = route("Explain the refund policy", tenant_a)
    assert decision.agent == "docs"
    assert decision.model_tier == "small"
    assert decision.reason == "docs_pattern | short_question"


def test_docs_long_routes_to_docs_large(tenant_a: Tenant) -> None:
    question = "Please explain the refund policy " + ("and escalation procedure " * 10)
    assert len(question) > 200
    decision = route(question, tenant_a)
    assert decision.agent == "docs"
    assert decision.model_tier == "large"
    assert decision.reason == "docs_pattern | long_question"


def test_tenant_b_long_question_is_capped_to_small(tenant_b: Tenant) -> None:
    question = "Please explain the refund policy " + ("and escalation procedure " * 10)
    assert len(question) > 200
    decision = route(question, tenant_b)
    assert decision.agent == "docs"
    assert decision.model_tier == "small"
    assert "capped_by_tenant_policy" in decision.reason


def test_unknown_question_defaults_to_docs_small(tenant_a: Tenant) -> None:
    decision = route("Good morning, who is on call today?", tenant_a)
    assert decision.agent == "docs"
    assert decision.model_tier == "small"
    assert decision.reason == "default_docs | short_question"
