from dq.checks import (
    check_referential_payments,
    check_required_fields,
    check_row_counts,
    check_unique_orders,
    run_all,
)
from tests.conftest import AS_OF, BUSINESS_DATE


def test_clean_batch_has_no_findings(clean_conn):
    assert run_all(clean_conn, BUSINESS_DATE, AS_OF) == []


def test_clean_counts_balance(clean_conn):
    assert check_row_counts(clean_conn, BUSINESS_DATE) == []
    fact_count = clean_conn.execute("SELECT COUNT(*) FROM fact_orders").fetchone()[0]
    assert fact_count == 3


def test_required_fields_and_unique_keys(clean_conn):
    assert check_required_fields(clean_conn, BUSINESS_DATE) == []
    assert check_unique_orders(clean_conn) == []


def test_dirty_batch_rejects_null_customer_and_bad_amount(dirty_conn):
    reasons = {
        row[0]: row[1]
        for row in dirty_conn.execute("SELECT order_id, reason FROM reject_orders")
    }
    assert reasons["O-2002"] == "missing customer_id"
    assert reasons["O-2004"] == "invalid amount, timestamp, or payload"
    assert reasons["O-2003"] == "invalid status"


def test_orphan_payment_is_reported(dirty_conn):
    findings = check_referential_payments(dirty_conn, BUSINESS_DATE)
    assert findings
    assert findings[0]["sample"]["payment_id"] == "P-8099"
