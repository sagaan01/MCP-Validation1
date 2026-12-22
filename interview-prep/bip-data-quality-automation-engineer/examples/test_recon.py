from decimal import Decimal

import pytest

from recon import (
    amount_break,
    classify_merge,
    count_break,
    duplicate_surplus,
    tie_out_rejects,
    to_decimal,
    within_tolerance,
)


def test_header_versus_detail_breaks():
    assert count_break(10000, 9996) == 4
    assert amount_break("2500000.50", "2498800.50") == Decimal("1200.00")


def test_float_string_is_exact_with_decimal():
    assert to_decimal("0.10") + to_decimal("0.20") == Decimal("0.30")


def test_tolerance_accepts_rounding_and_rejects_a_real_break():
    assert within_tolerance(Decimal("0.01"), "0.01") is True
    assert within_tolerance(Decimal("0.02"), "0.01") is False


def test_duplicate_surplus_is_extra_rows_not_key_count():
    assert duplicate_surplus(10000, 9970) == 30
    with pytest.raises(ValueError):
        duplicate_surplus(10, 11)


def test_merge_indicator_labels():
    assert classify_merge("left_only") == "missing_in_target"
    assert classify_merge("both") == "matched_key"
    with pytest.raises(ValueError):
        classify_merge("inner")


def test_reject_file_explains_amount_break():
    result = tie_out_rejects("1200.00", ["300.00", "900.00"])
    assert result["explained"] is True
    short = tie_out_rejects("1200.00", ["300.00"])
    assert short["explained"] is False
