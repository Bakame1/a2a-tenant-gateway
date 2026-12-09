"""Configuration loading, environment variables, and structured JSON logging."""

import logging
import os
from pathlib import Path

import structlog
import yaml
from dotenv import load_dotenv

from src.common.models import Tenant

load_dotenv()

_LOGGING_CONFIGURED = False


def configure_logging() -> None:
    """Configure structlog to emit single-line JSON logs."""
    global _LOGGING_CONFIGURED
    if _LOGGING_CONFIGURED:
        return
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.add_log_level,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        logger_factory=structlog.PrintLoggerFactory(),
        cache_logger_on_first_use=True,
    )
    _LOGGING_CONFIGURED = True


def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """Return a bound structured JSON logger for the given component name."""
    configure_logging()
    return structlog.get_logger(component=name)


def get_tenants_file() -> Path:
    """Return the configured path to tenants.yaml."""
    return Path(os.getenv("TENANTS_FILE", "tenants.yaml"))


def get_runtime_dir() -> Path:
    """Return the configured root directory for per-tenant runtime sessions."""
    return Path(os.getenv("RUNTIME_DIR", "runtime"))


def get_data_dir() -> Path:
    """Return the configured root directory for per-tenant seed docs."""
    return Path(os.getenv("DATA_DIR", "data"))


def get_agent_urls() -> dict[str, str]:
    """Return configured base URLs for downstream A2A agents."""
    return {
        "docs": os.getenv("DOCS_AGENT_URL", "http://localhost:8001"),
        "calculator": os.getenv("CALC_AGENT_URL", "http://localhost:8002"),
    }


def load_tenants(path: Path | None = None) -> dict[str, Tenant]:
    """Load tenant definitions from tenants.yaml keyed by tenant_id."""
    tenants_path = path or get_tenants_file()
    raw = yaml.safe_load(tenants_path.read_text(encoding="utf-8")) or {}
    tenants_raw = raw.get("tenants", {})
    tenants: dict[str, Tenant] = {}
    for tenant_id, cfg in tenants_raw.items():
        tenants[tenant_id] = Tenant(
            id=tenant_id,
            name=cfg["name"],
            api_key=cfg["api_key"],
            allowed_agents=cfg["allowed_agents"],
            max_tier=cfg["max_tier"],
        )
    return tenants
