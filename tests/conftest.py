"""Test fixtures: FakeClient subclass and orchestrator factory."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from orbit_tutor.client import ClientConfig, OrbitClient
from orbit_tutor.core import Tutor


class FakeClient(OrbitClient):
    def __init__(self, responder: Callable[[list[dict[str, str]]], str]):
        self.config = ClientConfig(
            api_key="test",
            base_url="http://test",
            model="fake",
            temperature=0.0,
            seed=42,
        )
        self._responder = responder

    def chat(  # type: ignore[override]
        self, messages: list[dict[str, str]], **overrides: object
    ) -> str:
        return self._responder(messages)


@pytest.fixture
def make_tutor():
    def _factory(payload: dict | str) -> Tutor:
        text = payload if isinstance(payload, str) else json.dumps(payload)
        return Tutor(client=FakeClient(responder=lambda _msgs: text))

    return _factory
