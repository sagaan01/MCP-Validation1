"""Read CSV, JSON, Parquet, and database rows into plain dictionaries."""

from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path


def read_csv(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def read_json(path: str | Path) -> list[dict]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError(f"JSON file must contain a list of records: {path}")
    return payload


def read_parquet(path: str | Path) -> list[dict]:
    import pandas as pd

    frame = pd.read_parquet(path)
    return frame.where(frame.notna(), None).to_dict(orient="records")


def fetch_all(conn: sqlite3.Connection, sql: str, params: dict | None = None) -> list[dict]:
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, params or {}).fetchall()
    return [dict(row) for row in rows]


def columns_of(rows: list[dict]) -> list[str]:
    if not rows:
        return []
    return list(rows[0].keys())
