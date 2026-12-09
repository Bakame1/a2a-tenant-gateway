"""Calculator A2A agent computing arithmetic deterministically before LLM phrasing.

Arithmetic is evaluated safely in Python rather than delegated to the LLM for
safety and correctness (see ADR-003).
"""

import ast
import operator
import re
from typing import Literal

from src.agents.base_agent import create_agent_app
from src.common.a2a_types import AgentCapabilities, AgentCard, AgentSkill
from src.llm.base import BaseLLM
from src.llm.factory import build_llm

EXPR_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*([+\-*/×÷])\s*(\d+(?:\.\d+)?)")

_ALLOWED_CHARS = set("0123456789+-*/(). ")
_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

CALC_CARD = AgentCard(
    name="calculator-agent",
    description="Evaluates arithmetic expressions safely",
    url="http://localhost:8002",
    version="0.1.0",
    capabilities=AgentCapabilities(streaming=False, pushNotifications=False),
    defaultInputModes=["text/plain"],
    defaultOutputModes=["text/plain"],
    skills=[AgentSkill(id="arithmetic", name="Arithmetic Calculator", tags=["math"])],
)


def _eval_ast_node(node: ast.AST) -> float:
    """Evaluate a strictly whitelisted arithmetic AST node without eval()."""
    if isinstance(node, ast.Expression):
        return _eval_ast_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN_OPS:
        left = _eval_ast_node(node.left)
        right = _eval_ast_node(node.right)
        return float(_BIN_OPS[type(node.op)](left, right))
    raise ValueError("Unsupported arithmetic expression")


def _safe_eval(expr: str) -> str:
    """Safely evaluate a normalized arithmetic string containing only allowed characters."""
    if not expr or any(ch not in _ALLOWED_CHARS for ch in expr):
        raise ValueError("Expression contains disallowed characters")
    tree = ast.parse(expr, mode="eval")
    value = _eval_ast_node(tree)
    if value.is_integer():
        return str(int(value))
    return str(round(value, 6))


def _compute_from_question(question: str) -> str:
    """Extract a binary arithmetic expression and evaluate it deterministically."""
    match = EXPR_PATTERN.search(question)
    if not match:
        return "no binary arithmetic expression found"
    left, op, right = match.group(1), match.group(2), match.group(3)
    normalized_op = {"×": "*", "÷": "/"}.get(op, op)
    try:
        return _safe_eval(f"{left} {normalized_op} {right}")
    except ZeroDivisionError:
        return "division by zero is undefined"


def make_calc_handler(llm: BaseLLM | None = None):
    """Build the request handler for the calculator agent."""
    active_llm = llm or build_llm()

    def handle_calc(question: str, tenant_id: str, tier: Literal["small", "large"]) -> str:
        del tenant_id  # Logged in base_agent; not needed for stateless arithmetic.
        result = _compute_from_question(question)
        prompt = f"Question: {question}\nResult: {result}\nFormulate a concise answer."
        return active_llm.complete(prompt, tier)

    return handle_calc


app = create_agent_app(CALC_CARD, make_calc_handler())
