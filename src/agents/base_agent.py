"""FastAPI app factory implementing the A2A spec-lite agent endpoints (see ADR-001)."""

import json
import uuid
from collections.abc import Callable
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from src.common.a2a_types import (
    AgentCard,
    JsonRpcError,
    JsonRpcRequest,
    JsonRpcResponse,
    Message,
    Part,
)
from src.common.config import get_logger

AgentHandler = Callable[[str, str, Literal["small", "large"]], str]


def _error_response(req_id: str | int | None, code: int, message: str) -> JSONResponse:
    """Build a JSON-RPC 2.0 error response."""
    payload = JsonRpcResponse(
        id=req_id,
        error=JsonRpcError(code=code, message=message),
    )
    return JSONResponse(content=payload.model_dump(exclude_none=True))


def create_agent_app(card: AgentCard, handler: AgentHandler) -> FastAPI:
    """Create a FastAPI app exposing /.well-known/agent.json and POST / message/send."""
    app = FastAPI(title=card.name, version=card.version)
    logger = get_logger(card.name)

    @app.get("/.well-known/agent.json", response_model=AgentCard)
    def get_agent_card() -> AgentCard:
        return card

    @app.post("/")
    async def handle_rpc(request: Request) -> JSONResponse:
        try:
            body = await request.json()
        except (ValueError, json.JSONDecodeError):
            return _error_response(None, -32600, "Invalid Request: malformed JSON")

        if not isinstance(body, dict):
            return _error_response(None, -32600, "Invalid Request")

        req_id = body.get("id")
        try:
            rpc_req = JsonRpcRequest.model_validate(body)
        except ValidationError:
            return _error_response(req_id, -32600, "Invalid Request")

        if rpc_req.method != "message/send":
            return _error_response(rpc_req.id, -32601, f"Method not found: {rpc_req.method}")

        params = rpc_req.params
        metadata = params.get("metadata") if isinstance(params, dict) else None
        if not isinstance(metadata, dict) or not isinstance(metadata.get("tenant_id"), str):
            return _error_response(
                rpc_req.id, -32602, "Invalid params: metadata.tenant_id required"
            )

        tenant_id = metadata["tenant_id"].strip()
        if not tenant_id:
            return _error_response(rpc_req.id, -32602, "Invalid params: empty tenant_id")

        raw_tier = metadata.get("model_tier", "small")
        if raw_tier not in ("small", "large"):
            return _error_response(rpc_req.id, -32602, "Invalid params: invalid model_tier")
        tier: Literal["small", "large"] = raw_tier

        msg_data = params.get("message")
        if not isinstance(msg_data, dict):
            return _error_response(rpc_req.id, -32602, "Invalid params: message required")

        parts = msg_data.get("parts")
        if not isinstance(parts, list) or not parts:
            return _error_response(rpc_req.id, -32602, "Invalid params: message.parts required")

        text_parts = [
            p.get("text", "")
            for p in parts
            if isinstance(p, dict) and p.get("type") == "text" and isinstance(p.get("text"), str)
        ]
        question = "\n".join(t for t in text_parts if t).strip()
        if not question:
            return _error_response(rpc_req.id, -32602, "Invalid params: empty text part")

        # Agents log propagated tenant_id and tier, but never enforce authorization (ADR-001).
        logger.info(
            "a2a_request",
            tenant_id=tenant_id,
            tier=tier,
            method=rpc_req.method,
        )

        try:
            answer = handler(question, tenant_id, tier)
        except Exception as exc:  # noqa: BLE001
            logger.error("a2a_handler_error", tenant_id=tenant_id, error=str(exc))
            return _error_response(rpc_req.id, -32603, "Internal error")

        result_msg = Message(
            kind="message",
            role="agent",
            parts=[Part(type="text", text=answer)],
            messageId=str(uuid.uuid4()),
        )
        response = JsonRpcResponse(id=rpc_req.id, result=result_msg)
        return JSONResponse(content=response.model_dump(exclude_none=True))

    return app
