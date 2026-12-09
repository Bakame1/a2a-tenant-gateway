"""Synchronous JSON-RPC 2.0 client for A2A spec-lite agents (see ADR-001)."""

import uuid
from typing import Literal

import httpx

from src.common.a2a_types import AgentCard, JsonRpcRequest, JsonRpcResponse, Message, Part


class A2AClientError(Exception):
    """Raised when an A2A agent returns a JSON-RPC error or invalid payload."""

    def __init__(self, code: int, message: str) -> None:
        super().__init__(f"JSON-RPC error {code}: {message}")
        self.code = code
        self.message = message


class A2AClient:
    """HTTP/JSON-RPC 2.0 client communicating with downstream A2A agents."""

    def __init__(self, client: httpx.Client | None = None) -> None:
        self._owns_client = client is None
        self._client = client or httpx.Client()

    def close(self) -> None:
        """Close the underlying httpx.Client if owned by this instance."""
        if self._owns_client:
            self._client.close()

    def fetch_agent_card(self, agent_url: str, timeout: float = 0.5) -> AgentCard:
        """Fetch and validate GET /.well-known/agent.json from an agent."""
        url = f"{agent_url.rstrip('/')}/.well-known/agent.json"
        resp = self._client.get(url, timeout=timeout)
        resp.raise_for_status()
        return AgentCard.model_validate(resp.json())

    def send_message(
        self,
        agent_url: str,
        text: str,
        tenant_id: str,
        model_tier: Literal["small", "large"],
        method: str = "message/send",
        include_tenant_id: bool = True,
        timeout: float = 30.0,
    ) -> str:
        """Send a JSON-RPC 2.0 message/send request and return the agent's text reply."""
        metadata: dict[str, str] = {"model_tier": model_tier}
        if include_tenant_id:
            metadata["tenant_id"] = tenant_id

        rpc_req = JsonRpcRequest(
            id=f"req-{uuid.uuid4().hex[:8]}",
            method=method,
            params={
                "message": Message(
                    role="user",
                    parts=[Part(type="text", text=text)],
                    messageId=f"m-{uuid.uuid4().hex[:8]}",
                ).model_dump(exclude_none=True),
                "metadata": metadata,
            },
        )

        resp = self._client.post(
            f"{agent_url.rstrip('/')}/",
            json=rpc_req.model_dump(),
            timeout=timeout,
        )
        resp.raise_for_status()
        rpc_resp = JsonRpcResponse.model_validate(resp.json())

        if rpc_resp.error is not None:
            raise A2AClientError(rpc_resp.error.code, rpc_resp.error.message)

        if rpc_resp.result is None:
            raise A2AClientError(-32603, "Empty result in JSON-RPC response")

        result_msg = (
            rpc_resp.result
            if isinstance(rpc_resp.result, Message)
            else Message.model_validate(rpc_resp.result)
        )
        if not result_msg.parts:
            raise A2AClientError(-32603, "Agent response contained no parts")
        return result_msg.parts[0].text
