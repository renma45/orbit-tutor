"""Pydantic schema + orchestrator for the tutor.

The schema acts as the contract between the LLM output and downstream code:
parse-fail = clear error, no half-baked rendering.
"""

from __future__ import annotations

import json

from pydantic import BaseModel, Field, ValidationError

from orbit_tutor.client import OrbitClient
from orbit_tutor.prompts import build_messages


class DerivationStep(BaseModel):
    step: str
    expression: str
    note: str


class Answer(BaseModel):
    value: str
    units: str


class Derivation(BaseModel):
    topic: str
    given: list[str] = Field(default_factory=list)
    unknown: str
    approach: str
    steps: list[DerivationStep] = Field(default_factory=list)
    answer: Answer
    intuition: str


class TutorResult(BaseModel):
    question: str
    derivation: Derivation | None = None
    error: str | None = None


class Tutor:
    def __init__(self, client: OrbitClient | None = None):
        self.client = client or OrbitClient()

    def ask(self, question: str) -> TutorResult:
        messages = build_messages(question)
        raw = self.client.chat(messages)

        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            return TutorResult(
                question=question,
                error=f"Model returned non-JSON output: {exc}",
            )

        try:
            derivation = Derivation.model_validate(data)
        except ValidationError as exc:
            return TutorResult(
                question=question,
                error=f"Schema validation failed: {exc.error_count()} issue(s)",
            )

        return TutorResult(question=question, derivation=derivation)
