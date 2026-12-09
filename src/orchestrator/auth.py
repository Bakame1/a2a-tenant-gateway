"""Tenant authentication and agent authorization helpers (see ADR-002)."""

from fastapi import Header, HTTPException

from src.common.config import load_tenants
from src.common.models import Tenant


def resolve_tenant(api_key: str | None, tenants: dict[str, Tenant] | None = None) -> Tenant:
    """Resolve an X-API-Key header to a configured Tenant, or raise HTTP 401."""
    if not api_key:
        raise HTTPException(status_code=401, detail="Missing X-API-Key header")

    tenant_map = tenants if tenants is not None else load_tenants()
    for tenant in tenant_map.values():
        if tenant.api_key == api_key:
            return tenant

    raise HTTPException(status_code=401, detail="Invalid API key")


def get_current_tenant(x_api_key: str | None = Header(default=None, alias="X-API-Key")) -> Tenant:
    """FastAPI dependency deriving the caller tenant solely from X-API-Key."""
    # Never read tenant_id from the request body to prevent tenant spoofing (ADR-002).
    return resolve_tenant(x_api_key)


def authorize_agent(tenant: Tenant, agent: str) -> None:
    """Enforce the tenant's allowed_agents policy, raising HTTP 403 on violation."""
    if agent not in tenant.allowed_agents:
        raise HTTPException(
            status_code=403,
            detail=f"agent '{agent}' not allowed for tenant '{tenant.id}'",
        )
