"""Runnable ETL validation helpers for the training guide.

Each function returns a result dictionary:
status: PASS or FAIL
check: validation name
failed_keys: business keys that broke the rule
detail: short evidence a tester can put in a defect
"""

from __future__ import annotations

import re
from decimal import Decimal
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
EMAIL_RE = re.compile(r"^[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]{2,}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def read_csv(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / name, dtype=str, keep_default_na=False)


def _result(check: str, failed_keys: list[str], detail: str) -> dict:
    status = "PASS" if not failed_keys else "FAIL"
    return {
        "check": check,
        "status": status,
        "failed_count": len(failed_keys),
        "failed_keys": failed_keys,
        "detail": detail if failed_keys else "No breaks found.",
    }


def record_count(source: pd.DataFrame, target: pd.DataFrame) -> dict:
    src_keys = set(source["customer_id"])
    tgt_keys = set(target.loc[target["is_current"] == "Y", "customer_id"])
    missing = sorted(src_keys - tgt_keys)
    extra = sorted(tgt_keys - src_keys)
    failed = [f"missing:{key}" for key in missing] + [f"extra:{key}" for key in extra]
    return _result(
        "record_count",
        failed,
        f"source={len(src_keys)} current_target={len(tgt_keys)} missing={missing} extra={extra}",
    )


def null_check(target: pd.DataFrame, columns: list[str]) -> dict:
    failed = []
    for column in columns:
        bad = target[target[column].str.strip() == ""]
        failed.extend(f"{row.customer_id}:{column}" for row in bad.itertuples())
    return _result("null_value", failed, "Blank mandatory values: " + ", ".join(failed))


def duplicate_check(target: pd.DataFrame) -> dict:
    current = target[target["is_current"] == "Y"]
    counts = current["customer_id"].value_counts()
    failed = sorted(counts[counts > 1].index.tolist())
    return _result("duplicate_record", failed, f"Duplicate current keys: {failed}")


def metadata_check(target: pd.DataFrame, expected_columns: list[str]) -> dict:
    actual = list(target.columns)
    missing = [column for column in expected_columns if column not in actual]
    extra = [column for column in actual if column not in expected_columns]
    failed = [f"missing_column:{column}" for column in missing] + [
        f"extra_column:{column}" for column in extra
    ]
    return _result("metadata", failed, f"expected={expected_columns} actual={actual}")


def direct_move(source: pd.DataFrame, target: pd.DataFrame, column: str) -> dict:
    current = target[target["is_current"] == "Y"][["customer_id", column]]
    merged = source[["customer_id", column]].merge(
        current, on="customer_id", how="inner", suffixes=("_src", "_tgt")
    )
    broken = merged[merged[f"{column}_src"] != merged[f"{column}_tgt"]]
    failed = broken["customer_id"].tolist()
    return _result("direct_move", failed, f"{column} mismatches: {failed}")


def transformation_rule(source: pd.DataFrame, target: pd.DataFrame) -> dict:
    expected = source.assign(email_expected=source["email"].str.strip().str.lower())
    current = target[target["is_current"] == "Y"][["customer_id", "email"]]
    merged = expected.merge(current, on="customer_id", how="inner", suffixes=("_src", "_tgt"))
    broken = merged[merged["email_tgt"] != merged["email_expected"]]
    failed = broken["customer_id"].tolist()
    return _result("transformation_rule", failed, f"Email not lowercased: {failed}")


def lookup_rule(source: pd.DataFrame, lookup: pd.DataFrame, target: pd.DataFrame) -> dict:
    expected = source.merge(lookup, on="country_code", how="left")
    current = target[target["is_current"] == "Y"][["customer_id", "country_name"]]
    merged = expected.merge(current, on="customer_id", how="inner")
    broken = merged[merged["country_name_x"] != merged["country_name_y"]]
    failed = broken["customer_id"].tolist()
    return _result("lookup_rule", failed, f"Country lookup mismatches: {failed}")


def default_value(source: pd.DataFrame, target: pd.DataFrame) -> dict:
    blank_status = source[source["status"].str.strip() == ""]["customer_id"]
    current = target[target["is_current"] == "Y"]
    failed = []
    for customer_id in blank_status:
        rows = current[current["customer_id"] == customer_id]
        if rows.empty or set(rows["status"]) != {"ACTIVE"}:
            failed.append(customer_id)
    return _result("default_value", failed, f"Blank source status not defaulted: {failed}")


def derived_column(source: pd.DataFrame, target: pd.DataFrame) -> dict:
    expected = source.assign(
        full_name_expected=source["first_name"].str.strip() + " " + source["last_name"].str.strip()
    )
    current = target[target["is_current"] == "Y"][["customer_id", "full_name"]]
    merged = expected.merge(current, on="customer_id", how="inner")
    broken = merged[merged["full_name"] != merged["full_name_expected"]]
    failed = broken["customer_id"].tolist()
    return _result("derived_column", failed, f"full_name mismatches: {failed}")


def email_format(target: pd.DataFrame) -> dict:
    current = target[target["is_current"] == "Y"]
    failed = [
        row.customer_id
        for row in current.itertuples()
        if not EMAIL_RE.match(row.email.strip())
    ]
    return _result("email_validation", failed, f"Invalid emails: {failed}")


def date_format(target: pd.DataFrame, column: str = "signup_date") -> dict:
    failed = [
        row.customer_id
        for row in target.itertuples()
        if not DATE_RE.match(getattr(row, column))
    ]
    return _result("date_format", failed, f"Bad {column}: {failed}")


def data_type_credit_limit(target: pd.DataFrame) -> dict:
    failed = []
    for row in target.itertuples():
        try:
            Decimal(row.credit_limit)
        except Exception:
            failed.append(row.customer_id)
    return _result("data_type", failed, f"Non-numeric credit_limit: {failed}")


def audit_columns(target: pd.DataFrame) -> dict:
    failed = []
    for row in target.itertuples():
        if not row.load_ts.strip() or row.source_system != "CRM":
            failed.append(row.customer_id)
    return _result("audit_column", failed, f"Audit breaks: {failed}")


def business_rule_credit_limit(target: pd.DataFrame) -> dict:
    failed = []
    for row in target.itertuples():
        if Decimal(row.credit_limit) < 0:
            failed.append(row.customer_id)
        if row.status == "INACTIVE" and Decimal(row.credit_limit) != Decimal("0.00"):
            failed.append(row.customer_id)
    return _result("business_rule", failed, f"Credit-limit rule breaks: {failed}")


def primary_key(target: pd.DataFrame) -> dict:
    counts = target["customer_sk"].value_counts()
    failed = sorted(counts[counts > 1].index.tolist())
    blank = target[target["customer_sk"].str.strip() == ""]["customer_id"].tolist()
    return _result("primary_key", failed + blank, f"Bad surrogate keys: {failed + blank}")


def referential_integrity(fact: pd.DataFrame, dim: pd.DataFrame) -> dict:
    current_sk = set(dim.loc[dim["is_current"] == "Y", "customer_sk"])
    failed = sorted(fact.loc[~fact["customer_sk"].isin(current_sk), "account_id"].tolist())
    return _result("referential_integrity", failed, f"Fact rows with no current customer: {failed}")


def uniqueness_business_key(target: pd.DataFrame) -> dict:
    return duplicate_check(target) | {"check": "uniqueness"}


def surrogate_key(target: pd.DataFrame) -> dict:
    failed = []
    for row in target.itertuples():
        if not str(row.customer_sk).isdigit():
            failed.append(row.customer_id)
    return _result("surrogate_key", failed, f"Non-numeric surrogate keys: {failed}")


def scd_type1_overwrite(previous: pd.DataFrame, current: pd.DataFrame, column: str) -> dict:
    """Type 1 keeps one row per key and overwrites the changed attribute."""
    failed = []
    for customer_id, group in current.groupby("customer_id"):
        if len(group) != 1:
            failed.append(customer_id)
    return _result("dim_type1", failed, f"Type 1 expects one row per key: {failed}")


def scd_type2_history(history: pd.DataFrame) -> dict:
    failed = []
    for customer_id, group in history.groupby("customer_id"):
        current_rows = group[group["is_current"] == "Y"]
        if len(current_rows) != 1:
            failed.append(f"{customer_id}:current_count={len(current_rows)}")
        ordered = group.sort_values("effective_start")
        previous_end = None
        for row in ordered.itertuples():
            if previous_end and row.effective_start <= previous_end and row.is_current == "Y":
                # overlapping current window is a break when two current rows exist
                pass
            if row.is_current == "Y" and row.effective_end != "9999-12-31":
                failed.append(f"{customer_id}:open_end")
            if row.is_current == "N" and row.effective_end == "9999-12-31":
                failed.append(f"{customer_id}:closed_row_still_open")
            previous_end = row.effective_end
    return _result("dim_type2", failed, f"SCD2 breaks: {failed}")


def fact_balance(source_account: pd.DataFrame, fact: pd.DataFrame) -> dict:
    merged = source_account.merge(fact, on="account_id", how="left", suffixes=("_src", "_tgt"))
    failed = []
    for row in merged.itertuples():
        if pd.isna(row.balance_tgt) or Decimal(row.balance_src) != Decimal(row.balance_tgt):
            failed.append(row.account_id)
    extra = sorted(set(fact["account_id"]) - set(source_account["account_id"]))
    failed.extend(extra)
    return _result("fact_table", failed, f"Fact balance or grain breaks: {failed}")


def fact_dim_relationship(fact: pd.DataFrame, dim: pd.DataFrame) -> dict:
    return referential_integrity(fact, dim) | {"check": "fact_dim_relationship"}


def full_load(source: pd.DataFrame, target: pd.DataFrame) -> dict:
    result = record_count(source, target)
    result["check"] = "full_load"
    return result


def incremental_load(previous_ids: set[str], source: pd.DataFrame, target: pd.DataFrame) -> dict:
    new_ids = set(source["customer_id"]) - previous_ids
    current_ids = set(target.loc[target["is_current"] == "Y", "customer_id"])
    missing_new = sorted(new_ids - current_ids)
    return _result(
        "incremental_load",
        missing_new,
        f"New source keys missing from target: {missing_new}",
    )


def truncate_and_load(source: pd.DataFrame, target: pd.DataFrame, leftover_ids: set[str]) -> dict:
    current_ids = set(target.loc[target["is_current"] == "Y", "customer_id"])
    stale = sorted(current_ids & leftover_ids)
    missing = sorted(set(source["customer_id"]) - current_ids)
    failed = [f"stale:{key}" for key in stale] + [f"missing:{key}" for key in missing]
    return _result("truncate_load", failed, f"stale={stale} missing={missing}")


def cdc_apply(changes: pd.DataFrame, target: pd.DataFrame) -> dict:
    current_ids = set(target.loc[target["is_current"] == "Y", "customer_id"])
    failed = []
    for row in changes.itertuples():
        if row.operation in {"I", "U"} and row.customer_id not in current_ids:
            failed.append(f"{row.customer_id}:{row.operation}:missing")
        if row.operation == "D" and row.customer_id in current_ids:
            failed.append(f"{row.customer_id}:D:still_current")
    return _result("cdc", failed, f"CDC apply breaks: {failed}")


def standardization(target: pd.DataFrame) -> dict:
    current = target[target["is_current"] == "Y"]
    failed = [
        row.customer_id
        for row in current.itertuples()
        if row.email != row.email.strip().lower()
    ]
    return _result("standardization", failed, f"Email not standardized: {failed}")


def mandatory_fields(target: pd.DataFrame) -> dict:
    return null_check(
        target[target["is_current"] == "Y"],
        ["customer_id", "email", "country_name", "status", "signup_date"],
    ) | {"check": "mandatory_field"}


def foreign_key(fact: pd.DataFrame, dim: pd.DataFrame) -> dict:
    return referential_integrity(fact, dim) | {"check": "foreign_key"}


EXPECTED_DIM_COLUMNS = [
    "customer_sk",
    "customer_id",
    "full_name",
    "email",
    "country_name",
    "status",
    "signup_date",
    "credit_limit",
    "is_current",
    "effective_start",
    "effective_end",
    "load_ts",
    "source_system",
]


def run_all_checks(use_clean_target: bool = False) -> list[dict]:
    source = read_csv("source_customer.csv")
    lookup = read_csv("country_lookup.csv")
    target_name = "target_dim_customer_clean.csv" if use_clean_target else "target_dim_customer.csv"
    target = read_csv(target_name)
    history = read_csv("previous_dim_customer.csv")
    accounts = read_csv("source_account.csv")
    fact = read_csv("target_fact_account.csv")
    changes = read_csv("cdc_customer_changes.csv")
    previous_ids = {"C001", "C002", "C003", "C004", "C005"}

    return [
        record_count(source, target),
        null_check(target, ["status"]),
        duplicate_check(target),
        metadata_check(target, EXPECTED_DIM_COLUMNS),
        direct_move(source, target, "signup_date"),
        transformation_rule(source, target),
        lookup_rule(source, lookup, target),
        default_value(source, target),
        derived_column(source, target),
        mandatory_fields(target),
        standardization(target),
        email_format(target),
        date_format(target),
        data_type_credit_limit(target),
        audit_columns(target),
        business_rule_credit_limit(target),
        primary_key(target),
        foreign_key(fact, target),
        referential_integrity(fact, target),
        uniqueness_business_key(target),
        surrogate_key(target),
        scd_type1_overwrite(history, target, "credit_limit"),
        scd_type2_history(history),
        fact_balance(accounts, fact),
        fact_dim_relationship(fact, target),
        full_load(source, target),
        incremental_load(previous_ids, source, target),
        truncate_and_load(source, target, leftover_ids={"C007"}),
        cdc_apply(changes, target),
    ]
