"""Pydantic domain models shared across the orchestrator and agents."""

from typing import Any, Literal

from pydantic import BaseModel


class Tenant(BaseModel):
    """Represents a tenant loaded from tenants.yaml and its policy limits."""

    id: str
    name: str
    api_key: str
    allowed_agents: list[str]
    max_tier: Literal["small", "large"]


class Routing(BaseModel):
    """Deterministic routing decision produced for a question and tenant."""

    agent: str
    model_tier: Literal["small", "large"]
    reason: str


class AskRequest(BaseModel):
    """Client payload for POST /ask.

    Note (ADR-002, ADR-003): tenant_id and model_tier are intentionally excluded;
    tenant_id comes from X-API-Key and model_tier comes from the router.
    """

    user_id: str
    session_id: str
    question: str


class AskResponse(BaseModel):
    """Response payload returned by POST /ask."""

    answer: str
    trace: dict[str, Any]
