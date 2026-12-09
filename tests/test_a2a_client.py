"""Unit tests for the synchronous A2A JSON-RPC client using httpx.MockTransport."""

import json

import httpx
import pytest

from src.orchestrator.a2a_client import A2AClient, A2AClientError


def _make_mock_transport() -> httpx.MockTransport:
    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content.decode("utf-8"))
        req_id = body.get("id")
        method = body.get("method")
        params = body.get("params", {})
        metadata = params.get("metadata", {})

        if method != "message/send":
            return httpx.Response(
                200,
                json={
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                },
            )

        if not metadata.get("tenant_id"):
            return httpx.Response(
                200,
                json={
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32602, "message": "Invalid params: metadata.tenant_id"},
                },
            )

        return httpx.Response(
            200,
            json={
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "kind": "message",
                    "role": "agent",
                    "parts": [{"type": "text", "text": "12 * 7 = 84."}],
                    "messageId": "m-resp-1",
                },
            },
        )

    return httpx.MockTransport(handler)


def test_send_message_success() -> None:
    client = A2AClient(client=httpx.Client(transport=_make_mock_transport()))
    answer = client.send_message(
        agent_url="http://localhost:8002",
        text="How much is 12 * 7?",
        tenant_id="tenant_a",
        model_tier="small",
    )
    assert answer == "12 * 7 = 84."


def test_send_message_unknown_method_returns_32601() -> None:
    client = A2AClient(client=httpx.Client(transport=_make_mock_transport()))
    with pytest.raises(A2AClientError) as exc_info:
        client.send_message(
            agent_url="http://localhost:8002",
            text="How much is 12 * 7?",
            tenant_id="tenant_a",
            model_tier="small",
            method="tasks/get",
        )
    assert exc_info.value.code == -32601


def test_send_message_missing_tenant_id_returns_32602() -> None:
    client = A2AClient(client=httpx.Client(transport=_make_mock_transport()))
    with pytest.raises(A2AClientError) as exc_info:
        client.send_message(
            agent_url="http://localhost:8002",
            text="How much is 12 * 7?",
            tenant_id="tenant_a",
            model_tier="small",
            include_tenant_id=False,
        )
    assert exc_info.value.code == -32602
