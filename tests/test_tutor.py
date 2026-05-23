"""Tests for the schema + orchestrator with offline FakeClient."""

from __future__ import annotations


def _good_payload() -> dict:
    return {
        "topic": "Geostationary orbit altitude",
        "given": ["Earth GM = 3.986e14 m^3/s^2", "Sidereal day = 86164 s"],
        "unknown": "Geostationary orbit altitude above mean Earth radius",
        "approach": "Use Kepler's third law with synchronous period.",
        "steps": [
            {
                "step": "Set sidereal period",
                "expression": "T = 86164 \\\\, s",
                "note": "One sidereal day for sync orbit",
            },
            {
                "step": "Apply Kepler's third law",
                "expression": "a = (GM \\\\, T^2 / (4 \\\\pi^2))^{1/3}",
                "note": "Solve for semi-major axis",
            },
        ],
        "answer": {"value": "35786", "units": "km altitude"},
        "intuition": "Sync with Earth's rotation requires ~42164 km radius.",
    }


def test_well_formed_payload(make_tutor):
    tutor = make_tutor(_good_payload())
    result = tutor.ask("What altitude is geostationary orbit?")

    assert result.error is None
    assert result.derivation is not None
    assert result.derivation.topic == "Geostationary orbit altitude"
    assert len(result.derivation.steps) == 2
    assert result.derivation.answer.value == "35786"


def test_invalid_json_returns_error(make_tutor):
    tutor = make_tutor("this is not json {")
    result = tutor.ask("anything")

    assert result.derivation is None
    assert result.error is not None
    assert "non-JSON" in result.error


def test_missing_required_field_fails_validation(make_tutor):
    bad = _good_payload()
    del bad["answer"]
    tutor = make_tutor(bad)
    result = tutor.ask("anything")

    assert result.derivation is None
    assert result.error is not None
    assert "validation" in result.error.lower()


def test_under_specified_problem_passthrough(make_tutor):
    payload = _good_payload()
    payload["unknown"] = "<insufficient data>"
    payload["steps"] = []
    tutor = make_tutor(payload)
    result = tutor.ask("How fast is a satellite?")

    assert result.error is None
    assert result.derivation is not None
    assert result.derivation.unknown == "<insufficient data>"
    assert len(result.derivation.steps) == 0
