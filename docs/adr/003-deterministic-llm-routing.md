# ADR-003: Deterministic LLM Routing and Safe Arithmetic

## Context

"LLM routing" balances cost, latency, and quality by dispatching simple queries to a small/fast model and complex queries to a large model, while selecting the right specialized agent. Using an LLM-based classifier for routing adds latency, non-determinism, API cost, and external dependencies inside unit tests.

## Decision

Use a pure, deterministic, rule-based router (`src/orchestrator/router.py`) combined with tenant policy caps and safe arithmetic evaluation:

1. **Agent selection**: Regex patterns route math expressions/keywords to `calculator`, documentation keywords to `docs`, and unrecognized questions to `docs` (`default_docs`).
2. **Tier selection**: Questions longer than 200 characters select `large` (`long_question`); shorter questions select `small` (`short_question`).
3. **Policy cap (no client tier selection)**: The client never chooses `model_tier`. If the router selects `large` for a tenant with `max_tier: "small"`, the router downgrades the tier to `small` and records `capped_by_tenant_policy (was large, ...)` in `routing_reason`.
4. **Calculator safety**: `calc_agent` extracts and evaluates binary arithmetic expressions deterministically via a whitelisted AST evaluator (`_safe_eval`), never delegating arithmetic calculation to an LLM or calling unsandboxed `eval()`. The LLM is used solely to phrase the final response.

## Consequences

- 100% explainable, reproducible, and testable without network calls.
- Every response includes a structured `trace.routing_reason` making cost/quality trade-offs visible.
- **Limitation**: Regex rules do not generalize to nuanced or ambiguous intents.

## Evolution

Replace or augment regex rules with a lightweight local intent classifier or feedback-driven routing table while preserving the tenant `max_tier` policy cap and `routing_reason` audit field.
