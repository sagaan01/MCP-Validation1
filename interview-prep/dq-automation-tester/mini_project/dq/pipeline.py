"""Load one orders-and-payments batch into SQLite.

Bad rows are rejected with a reason. A reload of the same batch replaces that
business date, so a rerun does not double the fact counts.
"""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zoneinfo import ZoneInfo

from dq.readers import columns_of, read_csv

ROOT = Path(__file__).resolve().parents[1]


def load_rules() -> dict:
    return json.loads((ROOT / "config" / "rules.json").read_text(encoding="utf-8"))


def connect(db_path: str | Path = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
    return conn


def parse_utc(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def business_date(ts_utc: str, timezone_name: str) -> str:
    local = parse_utc(ts_utc).astimezone(ZoneInfo(timezone_name))
    return local.date().isoformat()


def amount_to_cents(value: str) -> int:
    amount = Decimal(value)
    cents = amount * 100
    if cents != cents.to_integral_value():
        raise InvalidOperation("amount has more than 2 decimal places")
    return int(cents)


def item_count(payload_json: str) -> int:
    payload = json.loads(payload_json)
    items = payload.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("payload_json.items must be a non-empty list")
    total = 0
    for item in items:
        qty = item.get("qty")
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("each item qty must be a positive integer")
        total += qty
    return total


def _require_columns(rows: list[dict], required: list[str], label: str) -> None:
    observed = columns_of(rows)
    missing = [name for name in required if name not in observed]
    if missing:
        raise ValueError(f"{label} schema drift, missing columns: {missing}")


def load_customers(conn: sqlite3.Connection, path: str | Path) -> None:
    conn.execute("DELETE FROM dim_customer")
    for row in read_csv(path):
        conn.execute(
            """
            INSERT INTO dim_customer (
              customer_sk, customer_id, email, tier, effective_from, effective_to, is_current
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                int(row["customer_sk"]),
                row["customer_id"],
                row["email"],
                row["tier"],
                row["effective_from"],
                row["effective_to"] or None,
                int(row["is_current"]),
            ),
        )


def load_revenue_history(conn: sqlite3.Connection, path: str | Path) -> None:
    conn.execute("DELETE FROM daily_revenue")
    for row in read_csv(path):
        conn.execute(
            "INSERT INTO daily_revenue (business_date, revenue_cents) VALUES (?, ?)",
            (row["business_date"], int(row["revenue_cents"])),
        )


def current_customer_sk(conn: sqlite3.Connection, customer_id: str, on_date: str) -> int | None:
    row = conn.execute(
        """
        SELECT customer_sk
        FROM dim_customer
        WHERE customer_id = ?
          AND effective_from <= ?
          AND (effective_to IS NULL OR effective_to > ?)
        ORDER BY customer_sk
        """,
        (customer_id, on_date, on_date),
    ).fetchone()
    return None if row is None else int(row["customer_sk"])


def load_batch(
    conn: sqlite3.Connection,
    data_dir: str | Path,
    *,
    batch_id: str,
    business_day: str,
    loaded_at: str,
    rules: dict | None = None,
) -> dict:
    rules = rules or load_rules()
    data_dir = Path(data_dir)
    orders = read_csv(data_dir / "orders.csv")
    payments = read_csv(data_dir / "payments.csv")
    _require_columns(orders, rules["required_order_columns"], "orders")
    _require_columns(payments, rules["required_payment_columns"], "payments")

    if (data_dir / "customers.csv").exists():
        load_customers(conn, data_dir / "customers.csv")
    if (data_dir / "daily_revenue.csv").exists():
        load_revenue_history(conn, data_dir / "daily_revenue.csv")

    # Idempotent reload: replace this business date and this batch control row.
    conn.execute("DELETE FROM fact_orders WHERE business_date = ?", (business_day,))
    conn.execute("DELETE FROM fact_payments WHERE business_date = ?", (business_day,))
    conn.execute("DELETE FROM stg_orders WHERE business_date = ?", (business_day,))
    conn.execute("DELETE FROM stg_payments WHERE business_date = ?", (business_day,))
    conn.execute("DELETE FROM raw_orders")
    conn.execute("DELETE FROM raw_payments")
    conn.execute("DELETE FROM reject_orders")
    conn.execute("DELETE FROM batch_control WHERE batch_id = ?", (batch_id,))

    seen_orders: set[str] = set()
    accepted = 0
    rejected = 0
    tz_name = rules["business_timezone"]

    for row in orders:
        conn.execute(
            """
            INSERT INTO raw_orders (
              order_id, customer_id, order_ts, status, amount, currency, payload_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                row.get("order_id"),
                row.get("customer_id"),
                row.get("order_ts"),
                row.get("status"),
                row.get("amount"),
                row.get("currency"),
                row.get("payload_json"),
            ),
        )
        reason = _order_reject_reason(row, rules, seen_orders, tz_name, business_day)
        if reason:
            rejected += 1
            conn.execute(
                "INSERT INTO reject_orders (order_id, reason, raw_amount) VALUES (?, ?, ?)",
                (row.get("order_id"), reason, row.get("amount")),
            )
            continue
        seen_orders.add(row["order_id"])
        cents = amount_to_cents(row["amount"])
        day = business_date(row["order_ts"], tz_name)
        items = item_count(row["payload_json"])
        conn.execute(
            """
            INSERT INTO stg_orders (
              order_id, customer_id, order_ts_utc, business_date, status,
              amount_cents, currency, item_count
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                row["order_id"],
                row["customer_id"],
                row["order_ts"],
                day,
                row["status"],
                cents,
                row["currency"],
                items,
            ),
        )
        conn.execute(
            """
            INSERT INTO fact_orders (
              order_id, customer_id, customer_sk, business_date, status,
              amount_cents, currency, loaded_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                row["order_id"],
                row["customer_id"],
                current_customer_sk(conn, row["customer_id"], day),
                day,
                row["status"],
                cents,
                row["currency"],
                loaded_at,
            ),
        )
        accepted += 1

    seen_payments: set[str] = set()
    for row in payments:
        conn.execute(
            """
            INSERT INTO raw_payments (
              payment_id, order_id, paid_ts, amount, currency, method
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                row.get("payment_id"),
                row.get("order_id"),
                row.get("paid_ts"),
                row.get("amount"),
                row.get("currency"),
                row.get("method"),
            ),
        )
        if not row.get("payment_id") or row["payment_id"] in seen_payments:
            continue
        try:
            cents = amount_to_cents(row["amount"])
            day = business_date(row["paid_ts"], tz_name)
        except (InvalidOperation, ValueError, KeyError):
            continue
        if row.get("currency") not in rules["allowed_currency"]:
            continue
        if row.get("method") not in rules["allowed_payment_method"]:
            continue
        seen_payments.add(row["payment_id"])
        conn.execute(
            """
            INSERT INTO stg_payments (
              payment_id, order_id, paid_ts_utc, business_date, amount_cents, currency, method
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                row["payment_id"],
                row.get("order_id"),
                row["paid_ts"],
                day,
                cents,
                row["currency"],
                row["method"],
            ),
        )
        # Late payments are kept. The DQ check decides whether the order exists.
        conn.execute(
            """
            INSERT INTO fact_payments (
              payment_id, order_id, business_date, amount_cents, currency, loaded_at
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            (row["payment_id"], row.get("order_id"), day, cents, row["currency"], loaded_at),
        )

    conn.execute(
        """
        INSERT INTO batch_control (
          batch_id, business_date, source_order_count, accepted_order_count,
          rejected_order_count, source_payment_count, loaded_at, observed_order_columns
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            batch_id,
            business_day,
            len(orders),
            accepted,
            rejected,
            len(payments),
            loaded_at,
            ",".join(columns_of(orders)),
        ),
    )
    conn.commit()
    return {"accepted": accepted, "rejected": rejected, "payments": len(seen_payments)}


def _order_reject_reason(
    row: dict,
    rules: dict,
    seen_orders: set[str],
    tz_name: str,
    business_day: str,
) -> str | None:
    order_id = (row.get("order_id") or "").strip()
    if not order_id:
        return "missing order_id"
    if order_id in seen_orders:
        return "duplicate order_id"
    if not (row.get("customer_id") or "").strip():
        return "missing customer_id"
    if row.get("status") not in rules["allowed_order_status"]:
        return "invalid status"
    if row.get("currency") not in rules["allowed_currency"]:
        return "invalid currency"
    try:
        amount_to_cents(row.get("amount") or "")
        day = business_date(row.get("order_ts") or "", tz_name)
        item_count(row.get("payload_json") or "")
    except (InvalidOperation, ValueError, json.JSONDecodeError, KeyError):
        return "invalid amount, timestamp, or payload"
    if day != business_day:
        return "order business date outside this batch"
    return None
