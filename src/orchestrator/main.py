"""Orchestrator FastAPI service handling auth, routing, policy, A2A calls, and logs."""

import time
import uuid
from datetime import UTC, datetime
from typing import Annotated

import httpx
from fastapi import Depends, FastAPI, HTTPException

from src.common.config import get_agent_urls, get_logger
from src.common.models import AskRequest, AskResponse, Tenant
from src.orchestrator.a2a_client import A2AClient, A2AClientError
from src.orchestrator.auth import authorize_agent, get_current_tenant
from src.orchestrator.router import route
from src.orchestrator.storage import append_turn, read_session

app = FastAPI(title="a2a-tenant-gateway-orchestrator", version="0.1.0")
logger = get_logger("orchestrator")


def get_a2a_client() -> A2AClient:
    """Provide an A2AClient instance (overridable in tests)."""
    return A2AClient()


@app.post("/ask", response_model=AskResponse)
def ask(
    payload: AskRequest,
    tenant: Annotated[Tenant, Depends(get_current_tenant)],
    client: Annotated[A2AClient, Depends(get_a2a_client)],
) -> AskResponse:
    """Authenticate tenant, route question, enforce policy, call A2A agent, persist JSONL."""
    started = time.perf_counter()
    trace_id = str(uuid.uuid4())
    routing = route(payload.question, tenant)
    authorize_agent(tenant, routing.agent)

    agent_urls = get_agent_urls()
    agent_url = agent_urls[routing.agent]

    try:
        answer = client.send_message(
            agent_url=agent_url,
            text=payload.question,
            tenant_id=tenant.id,
            model_tier=routing.model_tier,
        )
    except A2AClientError as exc:
        logger.error("a2a_rpc_error", trace_id=trace_id, code=exc.code, detail=exc.message)
        raise HTTPException(status_code=502, detail=f"Agent RPC error: {exc.message}") from exc
    except (httpx.HTTPError, ValueError) as exc:
        logger.error("a2a_transport_error", trace_id=trace_id, agent=routing.agent, error=str(exc))
        raise HTTPException(
            status_code=502, detail=f"Failed to reach agent '{routing.agent}'"
        ) from exc
    finally:
        client.close()

    latency_ms = int((time.perf_counter() - started) * 1000)
    trace = {
        "trace_id": trace_id,
        "tenant_id": tenant.id,
        "agent": routing.agent,
        "model_tier": routing.model_tier,
        "routing_reason": routing.reason,
        "latency_ms": latency_ms,
    }

    record = {
        "trace_id": trace_id,
        "timestamp": datetime.now(UTC).isoformat(),
        "tenant_id": tenant.id,
        "user_id": payload.user_id,
        "session_id": payload.session_id,
        "question": payload.question,
        "answer": answer,
        "agent": routing.agent,
        "model_tier": routing.model_tier,
        "routing_reason": routing.reason,
        "latency_ms": latency_ms,
    }
    append_turn(tenant.id, payload.session_id, record)
    logger.info("ask_completed", **trace)
    return AskResponse(answer=answer, trace=trace)


@app.get("/health")
def health(client: Annotated[A2AClient, Depends(get_a2a_client)]) -> dict[str, object]:
    """Check downstream A2A agent cards with a 500 ms timeout per agent."""
    statuses: dict[str, str] = {}
    try:
        for name, url in get_agent_urls().items():
            try:
                client.fetch_agent_card(url, timeout=0.5)
                statuses[name] = "up"
            except (httpx.HTTPError, ValueError):
                statuses[name] = "down"
    finally:
        client.close()

    overall = "ok" if all(state == "up" for state in statuses.values()) else "degraded"
    return {"status": overall, "agents": statuses}


@app.get("/sessions/{session_id}")
def get_session(
    session_id: str,
    tenant: Annotated[Tenant, Depends(get_current_tenant)],
) -> dict[str, object]:
    """Return session turns scoped strictly to the authenticated tenant (404 on miss)."""
    turns = read_session(tenant.id, session_id)
    if turns is None:
        # Return 404 (not 403) even if another tenant owns this session_id (ADR-002).
        raise HTTPException(status_code=404, detail="Session not found")
    return {"tenant_id": tenant.id, "session_id": session_id, "turns": turns}
