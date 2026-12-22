import pytest

from dq.checks import (
    check_duplicate_raw_orders,
    check_freshness,
    check_revenue,
    run_all,
)
from dq.pipeline import amount_to_cents, business_date, load_batch
from tests.conftest import AS_OF, BUSINESS_DATE, LOADED_AT, ROOT


def test_duplicate_raw_order_is_detected(dirty_conn):
    findings = check_duplicate_raw_orders(dirty_conn)
    assert findings[0]["sample"]["order_id"] == "O-2001"


def test_revenue_mismatch_is_detected(dirty_conn):
    findings = check_revenue(dirty_conn, BUSINESS_DATE)
    assert findings
    sample = findings[0]["sample"]
    assert sample["order_cents"] != sample["payment_cents"]


def test_late_evening_utc_order_stays_on_new_york_business_date(clean_conn):
    row = clean_conn.execute(
        "SELECT business_date FROM fact_orders WHERE order_id = 'O-1002'"
    ).fetchone()
    assert row["business_date"] == "2026-03-13"
    assert business_date("2026-03-14T03:30:00Z", "America/New_York") == "2026-03-13"


def test_stale_batch_fails_freshness(clean_conn):
    findings = check_freshness(clean_conn, BUSINESS_DATE, "2026-03-16T12:00:00Z")
    assert findings
    assert findings[0]["rule_id"] == "DQ-I04"


def test_reload_does_not_duplicate_facts(clean_conn):
    load_batch(
        clean_conn,
        ROOT / "data" / "clean",
        batch_id="orders-2026-03-13",
        business_day=BUSINESS_DATE,
        loaded_at=LOADED_AT,
    )
    count = clean_conn.execute("SELECT COUNT(*) FROM fact_orders").fetchone()[0]
    assert count == 3
    assert run_all(clean_conn, BUSINESS_DATE, AS_OF) == []


@pytest.mark.parametrize(
    "raw, cents",
    [("25.50", 2550), ("40.00", 4000), ("10.00", 1000)],
)
def test_amount_to_cents(raw, cents):
    assert amount_to_cents(raw) == cents
