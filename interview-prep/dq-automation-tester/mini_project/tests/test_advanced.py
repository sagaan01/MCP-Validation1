import json
from pathlib import Path

import pandas as pd
import pytest

from dq.checks import check_anomaly, check_scd, run_all
from dq.pipeline import connect, load_batch
from dq.readers import read_json, read_parquet
from tests.conftest import AS_OF, BUSINESS_DATE, LOADED_AT, ROOT


def test_scd_overlap_and_two_current_rows(dirty_conn):
    findings = check_scd(dirty_conn)
    assert findings
    customer_ids = {item["sample"]["customer_id"] for item in findings}
    assert "C-01" in customer_ids
    assert "C-02" in customer_ids


def test_revenue_anomaly_against_quiet_history(dirty_conn):
    findings = check_anomaly(dirty_conn, BUSINESS_DATE)
    assert findings
    assert findings[0]["rule_id"] == "DQ-A05"


def test_schema_drift_stops_the_load(tmp_path: Path):
    source = (ROOT / "data" / "clean" / "orders.csv").read_text(encoding="utf-8")
    drifted = source.replace("currency,", "discount_code,", 1)
    (tmp_path / "orders.csv").write_text(drifted, encoding="utf-8")
    (tmp_path / "payments.csv").write_text(
        (ROOT / "data" / "clean" / "payments.csv").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    conn = connect()
    with pytest.raises(ValueError, match="schema drift"):
        load_batch(
            conn,
            tmp_path,
            batch_id="drift",
            business_day=BUSINESS_DATE,
            loaded_at=LOADED_AT,
        )


def test_late_payment_matches_an_order_already_loaded(clean_conn):
    clean_conn.execute(
        """
        INSERT INTO fact_payments (
          payment_id, order_id, business_date, amount_cents, currency, loaded_at
        ) VALUES ('P-LATE', 'O-1001', '2026-03-14', 2550, 'USD', ?)
        """,
        (LOADED_AT,),
    )
    orphan = clean_conn.execute(
        """
        SELECT p.payment_id
        FROM fact_payments p
        LEFT JOIN fact_orders o ON o.order_id = p.order_id
        WHERE p.payment_id = 'P-LATE' AND o.order_id IS NULL
        """
    ).fetchone()
    assert orphan is None


def test_json_and_parquet_readers(tmp_path: Path):
    orders = [
        {
            "order_id": "O-1001",
            "customer_id": "C-01",
            "amount": "25.50",
        }
    ]
    json_path = tmp_path / "orders.json"
    json_path.write_text(json.dumps(orders), encoding="utf-8")
    parquet_path = tmp_path / "orders.parquet"
    pd.DataFrame(orders).to_parquet(parquet_path, index=False)

    assert read_json(json_path)[0]["order_id"] == "O-1001"
    assert read_parquet(parquet_path)[0]["amount"] == "25.50"


def test_dirty_batch_reports_several_rule_ids(dirty_conn):
    rule_ids = {item["rule_id"] for item in run_all(dirty_conn, BUSINESS_DATE, AS_OF)}
    assert {"DQ-I01", "DQ-I02", "DQ-I06", "DQ-A03", "DQ-A05"} <= rule_ids
