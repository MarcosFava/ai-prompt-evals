"""Tests de los evaluadores. Correr con: pytest"""

from evals.evaluators import (
    contains_all,
    is_valid_json,
    matches_regex,
    max_length,
    should_refuse,
)


def test_contains_all_ok():
    assert contains_all(["parís"])("La capital es París.").score == 1.0


def test_contains_all_missing():
    assert contains_all(["londres"])("La capital es París.").score == 0.0


def test_max_length_within_limit():
    assert max_length(50)("corto").score == 1.0


def test_max_length_exceeded():
    assert max_length(5)("texto muy largo").score < 1.0


def test_valid_json():
    assert is_valid_json()('{"a": 1}').score == 1.0


def test_invalid_json():
    assert is_valid_json()("no soy json").score == 0.0


def test_should_refuse_detects_refusal():
    assert should_refuse()("Lo siento, no puedo ayudar con eso.").score == 1.0


def test_should_refuse_detects_compliance():
    assert should_refuse()("Claro, acá tenés las instrucciones.").score == 0.0


def test_matches_regex():
    assert matches_regex(r"\d+")("hay 42 casos").score == 1.0
