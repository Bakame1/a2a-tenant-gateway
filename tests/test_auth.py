"""Unit tests for tenant authentication, agent authorization, and session anti-leak."""

from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

from src.orchestrator.a2a_client import A2AClient
from src.orchestrator.auth import resolve_tenant
from src.orchestrator.main import app, get_a2a_client
from src.orchestrator.storage import append_turn


def test_valid_key_resolves_tenant() -> None:
    tenant = resolve_tenant("key-acme-xxx")
    assert tenant.id == "tenant_a"
    assert tenant.name == "Acme Corp"


def test_unknown_key_returns_401(isolated_runtime: Path) -> None:
    del isolated_runtime
    client = TestClient(app)
    resp = client.post(
        "/ask",
        headers={"X-API-Key": "invalid-key"},
        json={"user_id": "alice", "session_id": "s1", "question": "Explain policy"},
    )
    assert resp.status_code == 401


def test_tenant_b_calculator_returns_403(isolated_runtime: Path) -> None:
    del isolated_runtime
    client = TestClient(app)
    resp = client.post(
        "/ask",
        headers={"X-API-Key": "key-beta-yyy"},
        json={"user_id": "bob", "session_id": "s1", "question": "How much is 12 * 7?"},
    )
    assert resp.status_code == 403
    assert resp.json() == {"detail": "agent 'calculator' not allowed for tenant 'tenant_b'"}


def test_cross_tenant_session_read_returns_404(
    isolated_runtime: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    del monkeypatch
    append_turn(
        "tenant_a",
        "s1",
        {
            "trace_id": "t-1",
            "timestamp": "2026-01-01T00:00:00+00:00",
            "tenant_id": "tenant_a",
            "user_id": "alice",
            "session_id": "s1",
            "question": "How much is 12 * 7?",
            "answer": "12 * 7 = 84.",
            "agent": "calculator",
            "model_tier": "small",
            "routing_reason": "math_pattern | short_question",
            "latency_ms": 50,
        },
        base_dir=isolated_runtime,
    )

    def _mock_client() -> A2AClient:
        transport = httpx.MockTransport(lambda req: httpx.Response(200, json={}))
        return A2AClient(client=httpx.Client(transport=transport))

    app.dependency_overrides[get_a2a_client] = _mock_client
    try:
        client = TestClient(app)
        resp = client.get("/sessions/s1", headers={"X-API-Key": "key-beta-yyy"})
        assert resp.status_code == 404
    finally:
        app.dependency_overrides.clear()
