"""Small reconciliation helpers used by the study-pack examples.

Amounts use Decimal so financial comparisons do not depend on binary floats.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Iterable


def to_decimal(value: object) -> Decimal:
    if isinstance(value, Decimal):
        return value
    if value is None or (isinstance(value, str) and value.strip() == ""):
        raise ValueError("amount is missing")
    return Decimal(str(value).strip())


def count_break(expected: int, actual: int) -> int:
    return expected - actual


def amount_break(expected: Decimal | str | int, actual: Decimal | str | int) -> Decimal:
    return to_decimal(expected) - to_decimal(actual)


def within_tolerance(difference: Decimal | str, tolerance: Decimal | str) -> bool:
    return abs(to_decimal(difference)) <= to_decimal(tolerance)


def duplicate_surplus(row_count: int, distinct_keys: int) -> int:
    if distinct_keys > row_count:
        raise ValueError("distinct keys cannot exceed row count")
    return row_count - distinct_keys


def classify_merge(indicator: str) -> str:
    labels = {
        "both": "matched_key",
        "left_only": "missing_in_target",
        "right_only": "unexpected_in_target",
    }
    try:
        return labels[indicator]
    except KeyError as exc:
        raise ValueError(f"unknown merge indicator: {indicator}") from exc


def tie_out_rejects(
    amount_break_value: Decimal | str,
    rejected_amounts: Iterable[Decimal | str | int],
) -> dict[str, Decimal | bool]:
    rejected_sum = sum((to_decimal(item) for item in rejected_amounts), Decimal("0"))
    difference = to_decimal(amount_break_value)
    return {
        "rejected_sum": rejected_sum,
        "amount_break": difference,
        "explained": rejected_sum == difference,
    }
