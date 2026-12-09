# a2a-tenant-gateway

<img width="1417" height="753" alt="excalidraw_overview" src="https://github.com/user-attachments/assets/30090af8-bc89-43ed-9039-4c9b181de045" />

A minimal orchestrator that demonstrates:

- **Cross-process A2A**: orchestrator (`:8000`), docs agent (`:8001`) and calculator agent (`:8002`) over JSON-RPC 2.0.
- **Deterministic routing**: regex + length rules choose the agent and the model tier (`small` / `large`).
- **Multi-tenancy**: API key, allowed agents, cost cap, sessions isolated on disk.

## 📖 Full documentation: [see the Wiki](../../wiki)

Architecture, diagrams, request flow, routing, tenant isolation, A2A protocol, demo scenarios and roadmap.

## Quick start

Prerequisites: Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/<you>/a2a-tenant-gateway.git
cd a2a-tenant-gateway
uv sync
make run     # terminal 1: starts the 3 services
make demo    # terminal 2: plays the 7 scenarios
make test    # unit tests
```

Choose the LLM: `LLM_PROVIDER=mock|gemini|ollama make run` (`mock` by default, no key needed).

## Design decisions

- [ADR-001: A2A spec-lite](docs/adr/001-a2a-spec-lite.md)
- [ADR-002: Tenant isolation by filesystem](docs/adr/002-tenant-isolation-by-filesystem.md)
- [ADR-003: Deterministic LLM routing](docs/adr/003-deterministic-llm-routing.md)
- [ADR-004: LLM provider abstraction](docs/adr/004-llm-provider-abstraction.md)

## License

MIT
