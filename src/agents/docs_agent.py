"""Documentation Q&A A2A agent serving per-tenant markdown documents."""

from pathlib import Path
from typing import Literal

from src.agents.base_agent import create_agent_app
from src.common.a2a_types import AgentCapabilities, AgentCard, AgentSkill
from src.common.config import get_data_dir
from src.llm.base import BaseLLM
from src.llm.factory import build_llm

DOCS_CARD = AgentCard(
    name="docs-agent",
    description="Answers questions from internal documentation",
    url="http://localhost:8001",
    version="0.1.0",
    capabilities=AgentCapabilities(streaming=False, pushNotifications=False),
    defaultInputModes=["text/plain"],
    defaultOutputModes=["text/plain"],
    skills=[AgentSkill(id="doc-qa", name="Documentation Q&A", tags=["docs"])],
)


def _load_tenant_chunks(tenant_id: str, data_dir: Path | None = None) -> list[str]:
    """Load markdown paragraphs strictly from data/{tenant_id}/docs/*.md (ADR-002)."""
    root = (data_dir or get_data_dir()).resolve()
    docs_dir = (root / tenant_id / "docs").resolve()
    if root not in docs_dir.parents or not docs_dir.is_dir():
        return []

    chunks: list[str] = []
    for md_file in sorted(docs_dir.glob("*.md")):
        content = md_file.read_text(encoding="utf-8")
        for block in content.split("\n\n"):
            cleaned = block.strip()
            if cleaned:
                chunks.append(cleaned)
    return chunks


def _select_top_chunks(question: str, chunks: list[str], top_k: int = 2) -> list[str]:
    """Score chunks by lowercased whitespace token overlap and return top_k."""
    if not chunks:
        return []
    query_tokens = question.lower().split()
    scored: list[tuple[int, int, str]] = []
    for idx, chunk in enumerate(chunks):
        chunk_tokens = chunk.lower().split()
        score = sum(chunk_tokens.count(tok) for tok in query_tokens)
        scored.append((score, -idx, chunk))
    scored.sort(reverse=True)
    return [item[2] for item in scored[:top_k]]


def make_docs_handler(llm: BaseLLM | None = None):
    """Build the request handler for the docs agent."""
    active_llm = llm or build_llm()

    def handle_docs(question: str, tenant_id: str, tier: Literal["small", "large"]) -> str:
        chunks = _load_tenant_chunks(tenant_id)
        top_chunks = _select_top_chunks(question, chunks, top_k=2)
        context = "\n\n".join(top_chunks) if top_chunks else "(no documentation available)"
        prompt = f"Question: {question}\n\nContext:\n{context}\n\nAnswer concisely."
        return active_llm.complete(prompt, tier)

    return handle_docs


app = create_agent_app(DOCS_CARD, make_docs_handler())
