"""OpenAI-compatible client wrapper.

Configured via env vars so the package works against MiMo's hosted endpoint,
a local vLLM/llama.cpp server, or any OpenAI-compatible relay without code
changes.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from openai import OpenAI


@dataclass
class ClientConfig:
    api_key: str
    base_url: str
    model: str
    temperature: float = 0.0
    seed: int = 42


def load_config_from_env() -> ClientConfig:
    return ClientConfig(
        api_key=os.environ.get("ORBIT_API_KEY", "missing"),
        base_url=os.environ.get(
            "ORBIT_BASE_URL", "https://api.mimo.xiaomi.com/v1"
        ),
        model=os.environ.get("ORBIT_MODEL", "mimo-v2.5-pro"),
    )


class OrbitClient:
    """Thin wrapper for chat completions with deterministic settings."""

    def __init__(self, config: ClientConfig | None = None):
        self.config = config or load_config_from_env()
        self._client = OpenAI(
            api_key=self.config.api_key,
            base_url=self.config.base_url,
        )

    def chat(
        self, messages: list[dict[str, str]], **overrides: object
    ) -> str:
        kwargs: dict[str, object] = {
            "model": self.config.model,
            "messages": messages,
            "temperature": self.config.temperature,
            "seed": self.config.seed,
        }
        kwargs.update(overrides)
        resp = self._client.chat.completions.create(**kwargs)
        return resp.choices[0].message.content or ""
