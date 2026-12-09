"""Pydantic models for the A2A spec-lite JSON-RPC 2.0 protocol (see ADR-001)."""

from typing import Any, Literal

from pydantic import BaseModel, Field


class AgentSkill(BaseModel):
    """Skill advertised in an A2A AgentCard."""

    id: str
    name: str
    tags: list[str]


class AgentCapabilities(BaseModel):
    """Capabilities supported by an A2A agent."""

    streaming: bool = False
    pushNotifications: bool = False


class AgentCard(BaseModel):
    """Metadata served at GET /.well-known/agent.json."""

    name: str
    description: str
    url: str
    version: str = "0.1.0"
    capabilities: AgentCapabilities
    defaultInputModes: list[str] = Field(default_factory=lambda: ["text/plain"])
    defaultOutputModes: list[str] = Field(default_factory=lambda: ["text/plain"])
    skills: list[AgentSkill]


class Part(BaseModel):
    """Content part inside an A2A message."""

    type: Literal["text"] = "text"
    text: str


class Message(BaseModel):
    """Message exchanged in A2A message/send requests and responses."""

    kind: str | None = None
    role: Literal["user", "agent"]
    parts: list[Part]
    messageId: str


class JsonRpcError(BaseModel):
    """Standard JSON-RPC 2.0 error object."""

    code: int
    message: str
    data: Any | None = None


class JsonRpcRequest(BaseModel):
    """JSON-RPC 2.0 request envelope."""

    jsonrpc: Literal["2.0"] = "2.0"
    id: str | int
    method: str
    params: dict[str, Any] = Field(default_factory=dict)


class JsonRpcResponse(BaseModel):
    """JSON-RPC 2.0 response envelope."""

    jsonrpc: Literal["2.0"] = "2.0"
    id: str | int | None = None
    result: Message | dict[str, Any] | None = None
    error: JsonRpcError | None = None
