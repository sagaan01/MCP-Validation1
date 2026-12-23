"""Pandas reconciliation examples for Module 2."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent / "data"


def reconcile_customers() -> pd.DataFrame:
    source = pd.read_csv(DATA / "source_customer.csv", dtype=str, keep_default_na=False)
    target = pd.read_csv(DATA / "target_dim_customer.csv", dtype=str, keep_default_na=False)
    current = target[target["is_current"] == "Y"]
    merged = source.merge(current, on="customer_id", how="outer", indicator=True)
    merged["break_type"] = merged["_merge"].map(
        {
            "both": "matched_key",
            "left_only": "missing_in_target",
            "right_only": "unexpected_in_target",
        }
    )
    return merged[["customer_id", "break_type"]]


def country_summary() -> pd.DataFrame:
    source = pd.read_csv(DATA / "source_customer.csv", dtype=str, keep_default_na=False)
    source["credit_limit"] = source["credit_limit"].astype(float)
    return (
        source.groupby("country_code", as_index=False)
        .agg(customer_count=("customer_id", "nunique"), credit_total=("credit_limit", "sum"))
        .sort_values("country_code")
    )
