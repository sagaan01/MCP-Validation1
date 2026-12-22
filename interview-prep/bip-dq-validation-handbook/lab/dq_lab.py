"""Runnable BIP-style data-quality lab.

Source trades are compared with the risk-position extract for one as-of date.
Amounts use Decimal. The functions return the broken keys, not only a count.
"""

from __future__ import annotations

import csv
import sqlite3
from decimal import Decimal, InvalidOperation
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
AS_OF = "2026-03-13"
ALLOWED_CCY = {"USD", "EUR"}


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def to_decimal(value: str) -> Decimal:
    text = (value or "").strip()
    if text == "":
        raise ValueError("amount is missing")
    return Decimal(text)


def load_sqlite() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript(
        """
        CREATE TABLE source_trades (
          as_of_date TEXT, trade_id TEXT, book_id TEXT, currency TEXT, notional TEXT
        );
        CREATE TABLE risk_positions (
          as_of_date TEXT, trade_id TEXT, book_id TEXT, currency TEXT, notional TEXT
        );
        CREATE TABLE trade_rejects (
          as_of_date TEXT, trade_id TEXT, reason_code TEXT, notional TEXT
        );
        """
    )
    for table, filename in (
        ("source_trades", "source_trades.csv"),
        ("risk_positions", "risk_positions.csv"),
        ("trade_rejects", "trade_rejects.csv"),
    ):
        rows = read_csv(filename)
        columns = list(rows[0].keys())
        placeholders = ", ".join("?" for _ in columns)
        conn.executemany(
            f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({placeholders})",
            [tuple(row[column] for column in columns) for row in rows],
        )
    conn.commit()
    return conn


def basic_profile(rows: list[dict[str, str]]) -> dict:
    keys = [row["trade_id"] for row in rows]
    blank_keys = sum(1 for key in keys if not key.strip())
    return {
        "row_count": len(rows),
        "blank_trade_ids": blank_keys,
        "distinct_trade_ids": len({key for key in keys if key.strip()}),
    }


def invalid_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    bad = []
    seen: set[str] = set()
    for row in rows:
        trade_id = row["trade_id"].strip()
        reasons = []
        if not trade_id:
            reasons.append("missing trade_id")
        elif trade_id in seen:
            reasons.append("duplicate trade_id")
        else:
            seen.add(trade_id)
        if row["currency"] not in ALLOWED_CCY:
            reasons.append("currency not allowed")
        try:
            to_decimal(row["notional"])
        except (InvalidOperation, ValueError):
            reasons.append("notional is not a decimal")
        if reasons:
            bad.append({"trade_id": trade_id or "(blank)", "reasons": ", ".join(reasons)})
    return bad


def reconcile(source: list[dict[str, str]], target: list[dict[str, str]]) -> dict:
    source_map = {row["trade_id"]: to_decimal(row["notional"]) for row in source}
    target_map = {row["trade_id"]: to_decimal(row["notional"]) for row in target}
    missing_in_target = sorted(set(source_map) - set(target_map))
    unexpected_in_target = sorted(set(target_map) - set(source_map))
    amount_breaks = []
    for trade_id in sorted(set(source_map) & set(target_map)):
        difference = source_map[trade_id] - target_map[trade_id]
        if difference != 0:
            amount_breaks.append(
                {
                    "trade_id": trade_id,
                    "source": str(source_map[trade_id]),
                    "target": str(target_map[trade_id]),
                    "difference": str(difference),
                }
            )
    source_total = sum(source_map.values(), Decimal("0"))
    target_total = sum(target_map.values(), Decimal("0"))
    return {
        "source_count": len(source_map),
        "target_count": len(target_map),
        "source_total": str(source_total),
        "target_total": str(target_total),
        "total_difference": str(source_total - target_total),
        "missing_in_target": missing_in_target,
        "unexpected_in_target": unexpected_in_target,
        "amount_breaks": amount_breaks,
    }


def explain_difference(recon: dict, rejects: list[dict[str, str]], source: list[dict[str, str]], target: list[dict[str, str]]) -> dict:
    source_map = {row["trade_id"]: to_decimal(row["notional"]) for row in source}
    target_map = {row["trade_id"]: to_decimal(row["notional"]) for row in target}
    reject_ids = {row["trade_id"] for row in rejects}
    missing_amount = sum((source_map[key] for key in recon["missing_in_target"]), Decimal("0"))
    unexpected_amount = sum((target_map[key] for key in recon["unexpected_in_target"]), Decimal("0"))
    matched_break = sum((Decimal(item["difference"]) for item in recon["amount_breaks"]), Decimal("0"))
    explained_missing = all(key in reject_ids for key in recon["missing_in_target"])
    rebuilt = missing_amount + matched_break - unexpected_amount
    return {
        "missing_amount": str(missing_amount),
        "unexpected_amount": str(unexpected_amount),
        "matched_amount_break": str(matched_break),
        "rebuilt_difference": str(rebuilt),
        "ties_to_total": rebuilt == Decimal(recon["total_difference"]),
        "missing_keys_explained_by_rejects": explained_missing,
        "unexplained_amount_breaks": [
            item["trade_id"] for item in recon["amount_breaks"]
        ],
    }


def sql_checks(conn: sqlite3.Connection) -> dict:
    missing = conn.execute(
        """
        SELECT s.trade_id
        FROM source_trades s
        LEFT JOIN risk_positions r
          ON r.trade_id = s.trade_id
         AND r.as_of_date = s.as_of_date
        WHERE s.as_of_date = ?
          AND r.trade_id IS NULL
        ORDER BY s.trade_id
        """,
        (AS_OF,),
    ).fetchall()
    amount_breaks = conn.execute(
        """
        SELECT s.trade_id, s.notional AS source_notional, r.notional AS target_notional
        FROM source_trades s
        JOIN risk_positions r
          ON r.trade_id = s.trade_id
         AND r.as_of_date = s.as_of_date
        WHERE s.as_of_date = ?
          AND CAST(s.notional AS REAL) <> CAST(r.notional AS REAL)
        ORDER BY s.trade_id
        """,
        (AS_OF,),
    ).fetchall()
    return {
        "missing_in_target": [row["trade_id"] for row in missing],
        "amount_breaks": [dict(row) for row in amount_breaks],
    }


def run_report() -> dict:
    source = read_csv("source_trades.csv")
    target = read_csv("risk_positions.csv")
    rejects = read_csv("trade_rejects.csv")
    dirty = read_csv("dirty_trades.csv")
    recon = reconcile(source, target)
    return {
        "source_profile": basic_profile(source),
        "dirty_profile": basic_profile(dirty),
        "dirty_invalid_rows": invalid_rows(dirty),
        "reconciliation": recon,
        "explanation": explain_difference(recon, rejects, source, target),
        "sql": sql_checks(load_sqlite()),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_report(), indent=2))
