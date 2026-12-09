# ADR-004: LLM Provider Abstraction

## Context

The gateway must satisfy three distinct operational requirements without changing application code:
1. **Reproducibility and zero-dependency tests** (`mock`).
2. **Pragmatic cloud inference** (`gemini` via Google AI Studio).
3. **Sovereign / on-premise execution** (`ollama` for local models).

## Decision

Define a single abstract interface `BaseLLM` (`src/llm/base.py`) with `complete(prompt: str, tier: Literal["small", "large"]) -> str`, selected at startup by `LLM_PROVIDER` in `src/llm/factory.py`:

- `mock` (default): Deterministic `MockLLM` using `hashlib.md5` (avoiding Python's process-randomized `hash()`) plus simulated tier latency (`50 ms` small, `400 ms` large).
- `gemini`: `GeminiLLM` using the `google-genai` SDK (`google.genai.Client`), mapping `small` to `gemini-3.5-flash-lite` and `large` to `gemini-3.5-flash`.
- `ollama`: `OllamaLLM` using the `ollama` client against `http://localhost:11434`.

## Consequences

- Switching between offline demos, cloud inference, and local sovereign models requires only changing `LLM_PROVIDER` in the environment.
- Unit tests remain fast, offline, and deterministic.
- **Transparency note**: The `ollama` provider is provided to demonstrate the sovereignty path, but it has **not been tested by the author**, who does not have Ollama installed locally.

## Evolution

Validate the `ollama` path on a machine with Ollama installed and add an OpenAI-compatible provider adapter for sovereign European cloud endpoints (such as OVHcloud or Scaleway AI Endpoints).
