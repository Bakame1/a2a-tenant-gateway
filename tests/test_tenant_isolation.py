"""Unit tests verifying physical filesystem isolation between tenants."""

from pathlib import Path

from src.orchestrator.storage import append_turn, read_session


def test_two_tenants_create_distinct_session_files(isolated_runtime: Path) -> None:
    append_turn("tenant_a", "s1", {"tenant_id": "tenant_a", "question": "q1"})
    append_turn("tenant_b", "s1", {"tenant_id": "tenant_b", "question": "q2"})

    file_a = isolated_runtime / "tenant_a" / "sessions" / "s1.jsonl"
    file_b = isolated_runtime / "tenant_b" / "sessions" / "s1.jsonl"

    assert file_a.exists()
    assert file_b.exists()
    assert file_a != file_b


def test_session_records_have_no_cross_contamination(isolated_runtime: Path) -> None:
    del isolated_runtime
    append_turn("tenant_a", "s1", {"tenant_id": "tenant_a", "question": "acme secret"})
    append_turn("tenant_b", "s1", {"tenant_id": "tenant_b", "question": "beta secret"})

    turns_a = read_session("tenant_a", "s1")
    turns_b = read_session("tenant_b", "s1")

    assert turns_a is not None
    assert turns_b is not None
    assert len(turns_a) == 1
    assert len(turns_b) == 1
    assert turns_a[0]["tenant_id"] == "tenant_a"
    assert turns_a[0]["question"] == "acme secret"
    assert turns_b[0]["tenant_id"] == "tenant_b"
    assert turns_b[0]["question"] == "beta secret"
