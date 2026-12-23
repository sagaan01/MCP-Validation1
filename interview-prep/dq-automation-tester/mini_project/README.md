# ShopLane DQ mini project

Orders and payments pipeline used by the revision handbook.

```bash
python3 -m pytest -q
python3 -m dq.run
python3 -m dq.run --data data/dirty
```

- `data/clean` loads 3 orders and 3 payments for business date `2026-03-13` and should pass.
- `data/dirty` contains duplicates, nulls, a bad status, a revenue mismatch, an orphan payment, broken SCD history, and a revenue anomaly.
- Rules live in `config/rules.json`. Checks live in `dq/checks.py` and `sql/checks.sql`.
