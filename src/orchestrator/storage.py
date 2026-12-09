"""Per-tenant append-only JSONL session storage (see ADR-002)."""

import json
from pathlib import Path
from typing import Any

from src.common.config import get_runtime_dir


def _session_path(tenant_id: str, session_id: str, base_dir: Path | None = None) -> Path:
    """Resolve runtime/{tenant_id}/sessions/{session_id}.jsonl safely."""
    root = (base_dir or get_runtime_dir()).resolve()
    target = (root / tenant_id / "sessions" / f"{session_id}.jsonl").resolve()
    if root not in target.parents:
        raise ValueError("Invalid tenant_id or session_id path")
    return target


def append_turn(
    tenant_id: str,
    session_id: str,
    record: dict[str, Any],
    base_dir: Path | None = None,
) -> None:
    """Append a single conversation turn as JSONL in the tenant's isolated directory."""
    path = _session_path(tenant_id, session_id, base_dir=base_dir)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_session(
    tenant_id: str,
    session_id: str,
    base_dir: Path | None = None,
) -> list[dict[str, Any]] | None:
    """Read all recorded turns for a tenant's session, or return None if absent."""
    path = _session_path(tenant_id, session_id, base_dir=base_dir)
    if not path.exists():
        return None
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
