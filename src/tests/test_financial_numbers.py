"""Pure, isolated tests for the approved financial-token parsing contract.

No database, no workbook, no session: every case is a single source token.
The eleven groups below pin the binding owner decisions recorded in
``DB_ING_001_CANONICAL_INPUT_DTO_IMPLEMENTATION.md`` (Task 014A):

1. accounting parentheses negatives,
2. edge-trim allowlist,
3. internal whitespace / invisible characters,
4. ``source_kind`` validation precedence,
5. real-zero classification (never ``ZERO_FALLBACK``),
6. grouping and decimal separators,
7. digit scripts,
8. rejection of binary floats and unsupported objects,
9. no implicit rounding or scale change,
10. verbatim ``source_token`` provenance,
11. determinism / immutability of the result object.
"""
from decimal import Decimal

import pytest

from src.ingestion.common.financial_numbers import (
    FinancialNumber,
    parse_financial_number,
)


def _parse(raw, source_kind="TEXT"):
    return parse_financial_number(raw, source_kind=source_kind)


# --- group 1: accounting parentheses negatives ------------------------------

@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("(123)", Decimal("-123")),
        ("(123.45)", Decimal("-123.45")),
        ("(1,234)", Decimal("-1234")),
        ("(1,234,567.89)", Decimal("-1234567.89")),
        ("(۱۲۳)", Decimal("-123")),
        (" (123) ", Decimal("-123")),
    ],
)
def test_parenthesised_token_is_negative(raw, expected):
    result = _parse(raw)
    assert result.value == expected
    assert result.value_kind == "NEGATIVE"


@pytest.mark.parametrize(
    "raw",
    [
        "(123",
        "123)",
        "((123))",
        "(123))",
        "(-123)",
        "(+123)",
        "()",
        "( )",
        "(1,234",
    ],
)
def test_unbalanced_or_signed_parentheses_are_invalid(raw):
    result = _parse(raw)
    assert result.value is None
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "INVALID_NUMERIC_TOKEN"


def test_only_one_balanced_pair_is_accepted():
    assert _parse("(123)").value == Decimal("-123")
    assert _parse("((123))").value is None


# --- group 2: edge-trim allowlist ------------------------------------------

@pytest.mark.parametrize(
    "raw",
    [
        " 123 ",
        "\t123\t",
        "\u00a0123\u00a0",
        "\u202f123\u202f",
        "\u00a0\u202f 123 \t\u00a0",
    ],
)
def test_approved_edge_characters_are_trimmed(raw):
    result = _parse(raw)
    assert result.value == Decimal("123")
    assert result.value_kind == "NUMBER"


@pytest.mark.parametrize("raw", ["\n123", "123\n", "\r123", "\u2007123", "\u200b123"])
def test_non_allowlisted_edge_characters_are_not_trimmed(raw):
    result = _parse(raw)
    assert result.value is None
    assert result.value_kind == "INVALID"


def test_trim_never_uses_str_strip_semantics():
    # U+000B (vertical tab) is stripped by ``str.strip()`` but is not approved.
    assert _parse("\x0b123").value is None
    # U+001C..U+001F likewise.
    assert _parse("\x1c123").value is None


# --- group 3: internal whitespace and invisible characters -----------------

@pytest.mark.parametrize(
    "raw",
    [
        "1 234",
        "1\u00a0234",
        "1\u202f234",
        "1\t234",
        "1\u200c234",
        "1\u200d234",
        "1\u200e234",
        "1\u200f234",
        "1\u202a234",
        "1\u2066234",
        "1\u00ad234",
    ],
)
def test_internal_whitespace_and_invisible_characters_are_rejected(raw):
    result = _parse(raw)
    assert result.value is None
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "INVALID_NUMERIC_TOKEN"


# --- group 4: source_kind precedence ---------------------------------------

@pytest.mark.parametrize("raw", [None, "", "   ", "\t"])
def test_invalid_source_kind_wins_over_blank(raw):
    result = _parse(raw, source_kind="UNKNOWN")
    assert result.value is None
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "INVALID_SOURCE_KIND"


@pytest.mark.parametrize("source_kind", ["", "text", "numeric", "TEXT ", "NUMBER", None])
def test_source_kind_is_exactly_text_or_numeric(source_kind):
    result = _parse("1", source_kind=source_kind)
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "INVALID_SOURCE_KIND"


@pytest.mark.parametrize("raw", [None, "", "   "])
def test_valid_source_kind_with_blank_token_is_blank(raw):
    for source_kind in ("TEXT", "NUMERIC"):
        result = _parse(raw, source_kind=source_kind)
        assert result.value is None
        assert result.value_kind == "BLANK"
        assert result.diagnostic_code is None


def test_invalid_source_kind_comes_before_token_shape_errors():
    for raw in (None, "", "abc", 1.5, True, object()):
        result = _parse(raw, source_kind="UNKNOWN")
        assert result.diagnostic_code == "INVALID_SOURCE_KIND"


# --- group 5: real zero is never a fallback --------------------------------

@pytest.mark.parametrize(
    ("raw", "source_kind", "expected_kind"),
    [
        ("0", "NUMERIC", "NUMERIC_ZERO"),
        ("0", "TEXT", "TEXT_ZERO"),
        ("0.00", "NUMERIC", "NUMERIC_ZERO"),
        ("0.00", "TEXT", "TEXT_ZERO"),
        ("0.000", "TEXT", "TEXT_ZERO"),
        ("۰", "NUMERIC", "NUMERIC_ZERO"),
        ("٠", "TEXT", "TEXT_ZERO"),
        (0, "NUMERIC", "NUMERIC_ZERO"),
        (0, "TEXT", "TEXT_ZERO"),
        (Decimal("0.00"), "NUMERIC", "NUMERIC_ZERO"),
        ("-0", "NUMERIC", "NUMERIC_ZERO"),
        ("-0.0", "TEXT", "TEXT_ZERO"),
        ("(0)", "NUMERIC", "NUMERIC_ZERO"),
        ("(0.00)", "TEXT", "TEXT_ZERO"),
        ("(0)", "TEXT", "TEXT_ZERO"),
        (" 0 ", "TEXT", "TEXT_ZERO"),
    ],
)
def test_zero_is_classified_by_source_kind(raw, source_kind, expected_kind):
    result = _parse(raw, source_kind)
    assert result.value == Decimal("0")
    assert result.value_kind == expected_kind
    assert result.diagnostic_code is None


@pytest.mark.parametrize("raw", ["-0", "-0.00", "(0)", "(0.00)"])
def test_zero_never_keeps_a_negative_sign(raw):
    result = _parse(raw)
    assert result.value == 0
    assert not result.value.is_signed()


def test_zero_is_never_reported_as_zero_fallback():
    for raw in ("0", "-0", "(0)", 0, Decimal("0")):
        result = _parse(raw)
        assert result.value_kind in {"NUMERIC_ZERO", "TEXT_ZERO"}
        assert "FALLBACK" not in (result.diagnostic_code or "")


def test_zero_kinds_are_distinct_from_blank_and_negative():
    kinds = {
        _parse("0", "NUMERIC").value_kind,
        _parse("0", "TEXT").value_kind,
        _parse("").value_kind,
        _parse("-1").value_kind,
    }
    assert kinds == {"NUMERIC_ZERO", "TEXT_ZERO", "BLANK", "NEGATIVE"}


# --- group 6: grouping and decimal separators ------------------------------

@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("1,234", Decimal("1234")),
        ("1,234,567", Decimal("1234567")),
        ("1,234.5", Decimal("1234.5")),
        ("1٬234", Decimal("1234")),
        ("1،234", Decimal("1234")),
        ("1٫5", Decimal("1.5")),
        ("1٬234٫5", Decimal("1234.5")),
        ("-1,234.50", Decimal("-1234.50")),
        ("+1,234", Decimal("1234")),
    ],
)
def test_approved_separator_forms(raw, expected):
    assert _parse(raw).value == expected


@pytest.mark.parametrize(
    "raw",
    [
        "1,234٬567",
        "1.234٫5",
        "1.2.3",
        "1,,234",
        "12,34",
        "1,2345",
        ",1234",
        "1234,",
        "1,234.5.6",
        "1,234.5,6",
        "1,234,56",
        "1.",
        ".5",
        "1e5",
        "1E5",
        "abc",
        "12a",
        "-",
        "+",
        ".",
    ],
)
def test_malformed_or_ambiguous_separators_are_rejected(raw):
    result = _parse(raw)
    assert result.value is None
    assert result.value_kind in {"INVALID", "AMBIGUOUS"}
    assert result.diagnostic_code in {"INVALID_NUMERIC_TOKEN", "AMBIGUOUS_SEPARATOR"}


# --- group 7: digit scripts -------------------------------------------------

@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("۱۲۳۴", Decimal("1234")),
        ("١٢٣٤", Decimal("1234")),
        ("۱۲۳٫۴۵", Decimal("123.45")),
    ],
)
def test_persian_and_arabic_indic_digits(raw, expected):
    assert _parse(raw).value == expected


@pytest.mark.parametrize("raw", ["१२३", "１２３", "𝟏𝟐𝟑"])
def test_other_digit_scripts_are_rejected(raw):
    result = _parse(raw)
    assert result.value is None
    assert result.value_kind == "INVALID"


# --- group 8: floats and unsupported objects -------------------------------

@pytest.mark.parametrize("raw", [1.5, 0.0, float("nan"), float("inf")])
def test_binary_floats_are_never_accepted(raw):
    result = _parse(raw)
    assert result.value is None
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "BINARY_FLOAT_UNSUPPORTED"


@pytest.mark.parametrize("raw", [True, False])
def test_booleans_are_rejected(raw):
    result = _parse(raw)
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "INVALID_NUMERIC_TOKEN"


@pytest.mark.parametrize("raw", [object(), b"123", [1], {"a": 1}])
def test_unsupported_objects_are_rejected(raw):
    result = _parse(raw)
    assert result.value_kind == "INVALID"
    assert result.diagnostic_code == "INVALID_NUMERIC_TOKEN"


# --- group 9: no implicit rounding -----------------------------------------

def test_decimal_scale_is_preserved():
    result = _parse("12345678901234567890.1234567890123456789")
    assert result.value == Decimal("12345678901234567890.1234567890123456789")
    assert result.value.as_tuple().exponent == -19


def test_no_float_arithmetic_on_integer_input():
    result = _parse(2**62)
    assert result.value == Decimal(2**62)
    assert result.value_kind == "NUMBER"


def test_parsing_does_not_quantize_to_two_places():
    assert _parse("1.005").value == Decimal("1.005")
    assert _parse("0.1").value == Decimal("0.1")


# --- group 10: verbatim provenance -----------------------------------------

@pytest.mark.parametrize(
    "raw",
    [" 1,234.50 ", "\u00a0(123)\u202f", "۱۲۳", "0.00", "   "],
)
def test_source_token_is_preserved_verbatim(raw):
    assert _parse(raw).source_token == raw


def test_source_token_is_none_only_for_none_input():
    assert _parse(None).source_token is None
    assert _parse("").source_token == ""


# --- group 11: result object ----------------------------------------------

def test_result_is_frozen_and_slotted():
    result = _parse("1")
    assert isinstance(result, FinancialNumber)
    with pytest.raises(Exception):
        result.value = Decimal("2")  # type: ignore[misc]


def test_parser_is_deterministic_and_side_effect_free():
    assert _parse("1,234.5") == _parse("1,234.5")
    assert _parse("(1,234)") == _parse("(1,234)")
