from decimal import Decimal

from dq_lab import (
    basic_profile,
    explain_difference,
    invalid_rows,
    read_csv,
    reconcile,
    run_report,
    to_decimal,
)


def test_decimal_keeps_cents():
    assert to_decimal("250000.50") == Decimal("250000.50")


def test_clean_source_profile():
    profile = basic_profile(read_csv("source_trades.csv"))
    assert profile == {"row_count": 5, "blank_trade_ids": 0, "distinct_trade_ids": 5}


def test_dirty_file_finds_basic_defects():
    bad = invalid_rows(read_csv("dirty_trades.csv"))
    reasons = {row["trade_id"]: row["reasons"] for row in bad}
    assert "duplicate trade_id" in reasons["T-1002"]
    assert "missing trade_id" in reasons["(blank)"]
    assert "notional is not a decimal" in reasons["T-1006"]
    assert "currency not allowed" in reasons["T-1007"]


def test_reconciliation_separates_missing_extra_and_amount_breaks():
    recon = reconcile(read_csv("source_trades.csv"), read_csv("risk_positions.csv"))
    assert recon["source_total"] == "487000.50"
    assert recon["target_total"] == "476000.50"
    assert recon["total_difference"] == "11000.00"
    assert recon["missing_in_target"] == ["T-1004"]
    assert recon["unexpected_in_target"] == ["T-1099"]
    assert recon["amount_breaks"][0]["trade_id"] == "T-1005"
    assert recon["amount_breaks"][0]["difference"] == "1000.00"


def test_difference_ties_out_and_missing_key_is_rejected():
    source = read_csv("source_trades.csv")
    target = read_csv("risk_positions.csv")
    recon = reconcile(source, target)
    explanation = explain_difference(recon, read_csv("trade_rejects.csv"), source, target)
    assert explanation["ties_to_total"] is True
    assert explanation["rebuilt_difference"] == "11000.00"
    assert explanation["missing_keys_explained_by_rejects"] is True
    assert explanation["unexplained_amount_breaks"] == ["T-1005"]


def test_sql_finds_the_same_missing_key_and_amount_break():
    report = run_report()
    assert report["sql"]["missing_in_target"] == ["T-1004"]
    assert report["sql"]["amount_breaks"][0]["trade_id"] == "T-1005"
