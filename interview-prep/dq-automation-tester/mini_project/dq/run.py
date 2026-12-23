"""Run the clean or dirty batch and print data-quality findings."""

from __future__ import annotations

import argparse
from pathlib import Path

from dq.checks import run_all
from dq.pipeline import connect, load_batch

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=str(ROOT / "data" / "clean"))
    parser.add_argument("--business-date", default="2026-03-13")
    parser.add_argument("--as-of", default="2026-03-14T12:00:00Z")
    parser.add_argument("--loaded-at", default="2026-03-14T06:00:00Z")
    args = parser.parse_args()

    conn = connect()
    load_batch(
        conn,
        args.data,
        batch_id=f"orders-{args.business_date}",
        business_day=args.business_date,
        loaded_at=args.loaded_at,
    )
    findings = run_all(conn, args.business_date, args.as_of)
    if not findings:
        print("PASS no data-quality findings")
        return 0
    print(f"FAIL {len(findings)} findings")
    for item in findings:
        print(f"{item['rule_id']}: {item['message']} :: {item['sample']}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
