"""Deterministic rule-based router selecting agent and LLM tier (see ADR-003)."""

import re

from src.common.models import Routing, Tenant

MATH_PATTERN = re.compile(
    r"(\d+\s*[+\-*/×÷]\s*\d+|how much is|compute|calculate|sum of)", re.IGNORECASE
)
DOCS_PATTERN = re.compile(
    r"(document|policy|policies|wiki|explain|how to|procedure)", re.IGNORECASE
)


def route(question: str, tenant: Tenant) -> Routing:
    """Deterministically route a question to an agent and policy-capped LLM tier."""
    # Step 1: choose agent
    if MATH_PATTERN.search(question):
        agent, agent_reason = "calculator", "math_pattern"
    elif DOCS_PATTERN.search(question):
        agent, agent_reason = "docs", "docs_pattern"
    else:
        agent, agent_reason = "docs", "default_docs"

    # Step 2: choose tier
    if len(question) > 200:
        tier, tier_reason = "large", "long_question"
    else:
        tier, tier_reason = "small", "short_question"

    # Step 3: cap by tenant policy (client never chooses the tier; ADR-003)
    if tier == "large" and tenant.max_tier == "small":
        tier, tier_reason = "small", f"capped_by_tenant_policy (was large, {tier_reason})"

    return Routing(
        agent=agent,
        model_tier=tier,
        reason=f"{agent_reason} | {tier_reason}",
    )
