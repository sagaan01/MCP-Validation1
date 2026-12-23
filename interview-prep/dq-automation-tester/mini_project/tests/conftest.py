from pathlib import Path

import pytest

from dq.pipeline import connect, load_batch

ROOT = Path(__file__).resolve().parents[1]
BUSINESS_DATE = "2026-03-13"
AS_OF = "2026-03-14T12:00:00Z"
LOADED_AT = "2026-03-14T06:00:00Z"


@pytest.fixture
def clean_conn():
    conn = connect()
    load_batch(
        conn,
        ROOT / "data" / "clean",
        batch_id="orders-2026-03-13",
        business_day=BUSINESS_DATE,
        loaded_at=LOADED_AT,
    )
    return conn


@pytest.fixture
def dirty_conn():
    conn = connect()
    load_batch(
        conn,
        ROOT / "data" / "dirty",
        batch_id="orders-2026-03-13-dirty",
        business_day=BUSINESS_DATE,
        loaded_at=LOADED_AT,
    )
    return conn
