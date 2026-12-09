#!/usr/bin/env bash
set -euo pipefail

cleanup() {
    trap - EXIT INT TERM
    kill $(jobs -p) 2>/dev/null || true
}
trap cleanup EXIT INT TERM

uv run uvicorn src.agents.docs_agent:app --port 8001 &
uv run uvicorn src.agents.calc_agent:app --port 8002 &
uv run uvicorn src.orchestrator.main:app --port 8000 &
wait
