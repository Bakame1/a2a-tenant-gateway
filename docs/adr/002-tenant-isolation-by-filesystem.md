# ADR-002: Tenant Isolation by Filesystem

## Context

Multi-tenancy requires both access control (preventing unauthorized agent usage or cross-tenant reads) and physical data isolation. In a one-day demo without an external database server, introducing SQLite/Postgres row-level security or an external store adds operational overhead without improving clarity.

## Decision

Isolate tenant data and session transcripts at the filesystem level:

1. **Tenant resolution**: Every request derives `tenant_id` strictly from the `X-API-Key` HTTP header via `tenants.yaml`. Client request bodies never supply `tenant_id` or `model_tier`.
2. **Per-tenant seed documents**: Stored in `data/{tenant_id}/docs/*.md`.
3. **Per-tenant append-only JSONL logs**: Stored in `runtime/{tenant_id}/sessions/{session_id}.jsonl`.
4. **Anti-leak session reads**: `GET /sessions/{session_id}` reads only from `runtime/{tenant_id}/sessions/` for the authenticated tenant and returns HTTP `404` (never `403`) on miss, preventing existence leakage across tenants.

## Consequences

- **Strong, trivially auditable isolation**: Running `ls -R runtime/` and `cat` on session files directly proves physical separation.
- Zero database dependencies or migration scripts required.
- **Cost**: No cross-tenant analytical queries, no ACID transactions, and local disk persistence is tied to a single host.

## Evolution

Migrate session persistence to a shared relational database with Row-Level Security (RLS) keyed on `tenant_id`, and move document storage to per-tenant collections in a dedicated vector store.
