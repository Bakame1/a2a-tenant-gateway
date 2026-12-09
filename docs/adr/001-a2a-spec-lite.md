# ADR-001: A2A Spec-Lite Protocol Subset

## Context

Implementing the full Agent-to-Agent (A2A) specification—including asynchronous task lifecycles (`tasks/get`, `tasks/cancel`), Server-Sent Events (SSE) streaming, push notifications, and peer-to-peer discovery—within a one-day delivery budget is unrealistic. Conversely, replacing cross-process agent calls with in-process Python function calls would fail to demonstrate real network-boundary agent communication.

## Decision

Implement a strict, honest **spec-lite subset** of A2A across separate `uvicorn` HTTP processes (ports `8001` and `8002`):

1. **`GET /.well-known/agent.json`**: Serves an `AgentCard` declaring the agent's name, capabilities (`streaming: false`, `pushNotifications: false`), input/output modes, and skills.
2. **`POST /`**: Accepts JSON-RPC 2.0 requests supporting only the `message/send` method, carrying `params.message` and `params.metadata` (`tenant_id`, `model_tier`).
3. **Standard JSON-RPC error codes**: Reject unsupported methods with `-32601` (`Method not found`), missing `metadata.tenant_id` or malformed parameters with `-32602` (`Invalid params`), invalid envelopes with `-32600`, and unexpected failures with `-32603`.
4. **No agent-side authorization**: Authorization is enforced centrally by the orchestrator; agents log the propagated `tenant_id` for auditability.

## Consequences

- Proves real cross-process HTTP/JSON-RPC 2.0 communication and capability discovery (`/.well-known/agent.json`).
- Keeps client and server code small, synchronous, and testable with `httpx.MockTransport`.
- **Explicit limitation**: Full task lifecycle (`tasks/get`, `tasks/cancel`), SSE streaming, and push notifications are not implemented.

## Evolution

Add `tasks/get` and `tasks/cancel` backed by an async task store, followed by SSE streaming (`message/stream`) when long-running agent workflows are needed.
