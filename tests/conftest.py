"""Shared pytest fixtures for isolated runtime directories and test tenants."""

from pathlib import Path

import pytest

from src.common.models import Tenant


@pytest.fixture
def tenant_a() -> Tenant:
    """Tenant with full agent access and large model tier allowance."""
    return Tenant(
        id="tenant_a",
        name="Acme Corp",
        api_key="key-acme-xxx",
        allowed_agents=["docs", "calculator"],
        max_tier="large",
    )


@pytest.fixture
def tenant_b() -> Tenant:
    """Restricted tenant limited to docs agent and small model tier."""
    return Tenant(
        id="tenant_b",
        name="Beta Inc",
        api_key="key-beta-yyy",
        allowed_agents=["docs"],
        max_tier="small",
    )


@pytest.fixture
def isolated_runtime(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Redirect RUNTIME_DIR to a per-test temporary directory."""
    runtime_dir = tmp_path / "runtime"
    monkeypatch.setenv("RUNTIME_DIR", str(runtime_dir))
    return runtime_dir
