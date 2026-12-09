"""Google Gemini LLM provider backed by the google-genai SDK (see ADR-004)."""

import os
from typing import ClassVar, Literal

from google import genai

from src.llm.base import BaseLLM


class GeminiLLM(BaseLLM):
    """Gemini provider mapping small/large tiers to Gemini Flash models."""

    _TIER_MODELS: ClassVar[dict[str, str]] = {
        "small": "gemini-3.5-flash-lite",
        "large": "gemini-3.5-flash",
    }

    def __init__(self) -> None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "GEMINI_API_KEY is required when LLM_PROVIDER=gemini. "
                "Copy .env.example to .env and set GEMINI_API_KEY."
            )
        self._client = genai.Client(api_key=api_key)

    def complete(self, prompt: str, tier: Literal["small", "large"]) -> str:
        """Call the Gemini generate_content API for the tier-mapped model."""
        model_name = self._TIER_MODELS[tier]
        resp = self._client.models.generate_content(model=model_name, contents=prompt)
        return resp.text or ""
