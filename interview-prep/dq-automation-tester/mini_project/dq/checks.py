"""Data-quality rules. Each function returns failing rows, not a bare boolean."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timedelta
from decimal import Decimal

from dq.pipeline import load_rules
from dq.readers import fetch_all


def _findings(rule_id: str, rows: list[dict], message: str) -> list[dict]:
    return [
        {"rule_id": rule_id, "message": message, "sample": row}
        for row in rows
    ]


def check_row_counts(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    control = fetch_all(
        conn,
        "SELECT * FROM batch_control WHERE business_date = :business_date",
        {"business_date": business_date},
    )
    facts = fetch_all(
        conn,
        "SELECT COUNT(*) AS cnt FROM fact_orders WHERE business_date = :business_date",
        {"business_date": business_date},
    )[0]["cnt"]
    failures = []
    for row in control:
        if row["accepted_order_count"] != facts:
            failures.append(row)
        if row["source_order_count"] != row["accepted_order_count"] + row["rejected_order_count"]:
            failures.append(row)
    return _findings("DQ-B01", failures, "source, reject, and fact counts do not balance")


def check_required_fields(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rows = fetch_all(
        conn,
        """
        SELECT order_id
        FROM fact_orders
        WHERE business_date = :business_date
          AND (customer_id IS NULL OR status IS NULL OR amount_cents IS NULL OR currency IS NULL)
        """,
        {"business_date": business_date},
    )
    return _findings("DQ-B02", rows, "fact order is missing a required field")


def check_unique_orders(conn: sqlite3.Connection) -> list[dict]:
    rows = fetch_all(
        conn,
        """
        SELECT order_id, COUNT(*) AS cnt
        FROM fact_orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
        """,
    )
    return _findings("DQ-B03", rows, "fact order_id is not unique")


def check_referential_payments(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rows = fetch_all(
        conn,
        """
        SELECT p.payment_id, p.order_id
        FROM fact_payments p
        LEFT JOIN fact_orders o ON o.order_id = p.order_id
        WHERE p.business_date = :business_date
          AND o.order_id IS NULL
        """,
        {"business_date": business_date},
    )
    return _findings("DQ-B05", rows, "payment does not match an order")


def check_duplicate_raw_orders(conn: sqlite3.Connection) -> list[dict]:
    rows = fetch_all(
        conn,
        """
        SELECT order_id, customer_id, rn
        FROM (
          SELECT
            order_id,
            customer_id,
            ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_ts, customer_id) AS rn
          FROM raw_orders
          WHERE order_id IS NOT NULL AND order_id <> ''
        ) ranked
        WHERE rn > 1
        """,
    )
    return _findings("DQ-I01", rows, "raw orders contain a duplicate order_id")


def check_revenue(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rows = fetch_all(
        conn,
        """
        SELECT
          SUM(o.amount_cents) AS order_cents,
          SUM(p.amount_cents) AS payment_cents
        FROM fact_orders o
        JOIN fact_payments p ON p.order_id = o.order_id
        WHERE o.business_date = :business_date
          AND o.status IN ('PAID', 'SHIPPED')
        """,
        {"business_date": business_date},
    )
    failures = []
    for row in rows:
        if row["order_cents"] is None:
            continue
        if int(row["order_cents"]) != int(row["payment_cents"] or 0):
            failures.append(row)
    return _findings("DQ-I02", failures, "paid order total does not match payment total")


def check_allowed_status(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rules = load_rules()
    allowed = set(rules["allowed_order_status"])
    rows = fetch_all(
        conn,
        "SELECT order_id, status FROM fact_orders WHERE business_date = :business_date",
        {"business_date": business_date},
    )
    bad = [row for row in rows if row["status"] not in allowed]
    return _findings("DQ-I03", bad, "order status is outside the allowed list")


def check_freshness(conn: sqlite3.Connection, business_date: str, as_of: str) -> list[dict]:
    rules = load_rules()
    rows = fetch_all(
        conn,
        "SELECT batch_id, loaded_at FROM batch_control WHERE business_date = :business_date",
        {"business_date": business_date},
    )
    as_of_dt = datetime.fromisoformat(as_of.replace("Z", "+00:00"))
    limit = timedelta(hours=rules["freshness_hours"])
    stale = []
    for row in rows:
        loaded = datetime.fromisoformat(row["loaded_at"].replace("Z", "+00:00"))
        if as_of_dt - loaded > limit:
            stale.append(row)
    return _findings("DQ-I04", stale, "batch is older than the freshness SLA")


def check_business_dates(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rows = fetch_all(
        conn,
        """
        SELECT order_id, business_date
        FROM fact_orders
        WHERE business_date <> :business_date
        """,
        {"business_date": business_date},
    )
    # The loader writes only the requested business date. A row on another date
    # means a timezone or partition bug.
    return _findings("DQ-I05", rows, "fact order landed on the wrong business date")


def check_rejects(conn: sqlite3.Connection) -> list[dict]:
    rows = fetch_all(conn, "SELECT order_id, reason FROM reject_orders")
    return _findings("DQ-I06", rows, "order row was rejected")


def check_schema(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rules = load_rules()
    rows = fetch_all(
        conn,
        "SELECT observed_order_columns FROM batch_control WHERE business_date = :business_date",
        {"business_date": business_date},
    )
    failures = []
    required = rules["required_order_columns"]
    for row in rows:
        observed = row["observed_order_columns"].split(",")
        missing = [name for name in required if name not in observed]
        extra = [name for name in observed if name not in required]
        if missing or extra:
            failures.append({"missing": missing, "extra": extra})
    return _findings("DQ-A01", failures, "order file schema does not match the contract")


def check_scd(conn: sqlite3.Connection) -> list[dict]:
    multi = fetch_all(
        conn,
        """
        SELECT customer_id, COUNT(*) AS current_rows
        FROM dim_customer
        WHERE is_current = 1
        GROUP BY customer_id
        HAVING COUNT(*) > 1
        """,
    )
    overlap = fetch_all(
        conn,
        """
        SELECT a.customer_id, a.customer_sk AS left_sk, b.customer_sk AS right_sk
        FROM dim_customer a
        JOIN dim_customer b
          ON a.customer_id = b.customer_id
         AND a.customer_sk < b.customer_sk
         AND a.effective_from < COALESCE(b.effective_to, '9999-12-31')
         AND b.effective_from < COALESCE(a.effective_to, '9999-12-31')
        """,
    )
    return _findings("DQ-A03", multi + overlap, "customer history is not a valid SCD Type 2")


def check_anomaly(conn: sqlite3.Connection, business_date: str) -> list[dict]:
    rules = load_rules()
    today = fetch_all(
        conn,
        """
        SELECT COALESCE(SUM(amount_cents), 0) AS revenue_cents
        FROM fact_orders
        WHERE business_date = :business_date
          AND status IN ('PAID', 'SHIPPED')
        """,
        {"business_date": business_date},
    )[0]["revenue_cents"]
    history = fetch_all(
        conn,
        """
        SELECT revenue_cents
        FROM daily_revenue
        WHERE business_date < :business_date
        ORDER BY business_date DESC
        LIMIT 3
        """,
        {"business_date": business_date},
    )
    if len(history) < 3 or today is None:
        return []
    average = sum(row["revenue_cents"] for row in history) / len(history)
    if average == 0:
        return []
    ratio = abs(Decimal(today) - Decimal(str(average))) / Decimal(str(average))
    if ratio > Decimal(str(rules["anomaly_ratio"])):
        return _findings(
            "DQ-A05",
            [{"business_date": business_date, "today": today, "average": average}],
            "daily revenue moved beyond the anomaly threshold",
        )
    return []


def run_all(conn: sqlite3.Connection, business_date: str, as_of: str) -> list[dict]:
    findings: list[dict] = []
    findings += check_row_counts(conn, business_date)
    findings += check_required_fields(conn, business_date)
    findings += check_unique_orders(conn)
    findings += check_referential_payments(conn, business_date)
    findings += check_duplicate_raw_orders(conn)
    findings += check_revenue(conn, business_date)
    findings += check_allowed_status(conn, business_date)
    findings += check_freshness(conn, business_date, as_of)
    findings += check_business_dates(conn, business_date)
    findings += check_rejects(conn)
    findings += check_schema(conn, business_date)
    findings += check_scd(conn)
    findings += check_anomaly(conn, business_date)
    return findings
