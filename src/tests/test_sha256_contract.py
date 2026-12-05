"""Pure tests for the single shared SHA-256 contract (Task 014A, DB-ING-001).

Owner decision: digests are case-insensitive on input, canonical form is
lowercase, exactly 64 ASCII hex characters are required, and every ingestion
layer must use the same two functions so no layer can accept a digest that
another layer rejects.
"""
import pytest

from src.ingestion.common.sha256 import is_sha256, normalize_sha256

_LOWER = "0123456789abcdef" * 4
_UPPER = _LOWER.upper()
_MIXED = "0123456789AbCdEf" * 4


@pytest.mark.parametrize("value", [_LOWER, _UPPER, _MIXED])
def test_case_insensitive_input_is_valid(value):
    assert is_sha256(value) is True
    assert normalize_sha256(value) == _LOWER


def test_canonical_form_is_lowercase():
    assert normalize_sha256(_UPPER) == _UPPER.lower()
    assert normalize_sha256(_MIXED) == _MIXED.lower()


@pytest.mark.parametrize(
    "value",
    [
        _LOWER[:-1],          # 63 characters
        _LOWER + "0",         # 65 characters
        "",
        " ",
        "g" * 64,             # non-hex letter
        "z" * 64,
        _LOWER[:-1] + "-",    # non-hex symbol
        " " + _LOWER[:-1],    # embedded space
        _LOWER[:-1] + "\n",   # trailing newline
        "0x" + _LOWER[:-2],   # prefixed form
    ],
)
def test_wrong_length_or_non_hex_is_rejected(value):
    assert is_sha256(value) is False
    assert normalize_sha256(value) is None


@pytest.mark.parametrize("value", [None, 1, 0, b"0" * 64, ["0" * 64], object()])
def test_non_string_values_are_rejected(value):
    assert is_sha256(value) is False
    assert normalize_sha256(value) is None


def test_is_sha256_never_raises_and_agrees_with_normalize():
    for value in (_LOWER, _UPPER, "bad", None, 3.5, object()):
        assert is_sha256(value) is (normalize_sha256(value) is not None)


def test_normalize_is_idempotent():
    once = normalize_sha256(_MIXED)
    assert normalize_sha256(once) == once
