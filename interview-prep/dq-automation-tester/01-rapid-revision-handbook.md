# Data Quality Automation Tester — Rapid Revision Handbook

Role focus: Python and SQL for data-quality automation.  
Mini project: ShopLane orders and payments, in `mini_project/`.  
Assumption: this is a hands-on tester interview. Answers should show a check, a query, a result, and what you do when the check fails.

How to use this handbook the night before:

1. Read each concept as **plain meaning → technical meaning → why they ask**.
2. Run the mini project once: clean batch passes, dirty batch fails.
3. Say the short answers in section 4 out loud.
4. Finish with the cheat sheet.

```bash
cd interview-prep/dq-automation-tester/mini_project
python3 -m pytest -q
python3 -m dq.run
python3 -m dq.run --data data/dirty
```

Clean run prints `PASS no data-quality findings`. Dirty run exits 1 and prints rule ids such as `DQ-I02` and `DQ-B05`.

---

## 1. Core concepts

### 1.1 Data quality dimensions

**Completeness**

- Plain: every order that should be in the file is in the file, and every required field is filled.
- Technical: missing rows, missing columns, or nulls in mandatory fields.
- Why they ask: a dashboard can look fine while 200 orders never arrived.
- ShopLane: `O-2002` has a blank `customer_id`. The loader rejects it. `DQ-B02` also fails any fact row with a null required field.
- Trap: counting rows is not completeness. 3 rows can arrive and still miss `customer_id`.
- Follow-up: how do you tell a missing file from a file with missing fields?

**Accuracy**

- Plain: the stored value matches the real business value.
- Technical: amount, status, or customer on the warehouse row equals the source of truth, within an agreed tolerance.
- Why they ask: a row can be present and still be wrong.
- ShopLane: order `O-2005` is `50.00`, payment `P-8005` is `45.00`. Both rows exist. Revenue is still wrong.
- Trap: accuracy needs a trusted source. "The warehouse equals itself" proves nothing.
- Follow-up: what tolerance do you allow for money?

**Uniqueness**

- Plain: one business order should appear once.
- Technical: the grain key, here `order_id`, has no duplicate.
- Why they ask: duplicates inflate revenue and break joins.
- ShopLane: `O-2001` appears twice in `raw_orders`. `ROW_NUMBER()` keeps the first and flags `rn > 1`.
- Trap: `SELECT DISTINCT` hides the duplicate instead of reporting it.
- Follow-up: what is the grain of the payments table?

**Consistency**

- Plain: the same fact agrees across systems.
- Technical: order status, amount, and currency match between orders, payments, and the finance extract.
- Why they ask: each system can be internally clean and still disagree.
- ShopLane: paid order cents must equal payment cents for the same `business_date`.
- Trap: comparing totals without the same filter. Cancelled orders must not sit in the paid total.
- Follow-up: which system wins when they disagree?

**Timeliness / freshness**

- Plain: the data is recent enough to use.
- Technical: `loaded_at` or `max(event_ts)` is inside the SLA, for example 24 hours.
- Why they ask: a green job from yesterday can feed a stale dashboard today.
- ShopLane: clean batch loaded at `2026-03-14T06:00:00Z` is fresh at `2026-03-14T12:00:00Z`. The same batch is stale at `2026-03-16T12:00:00Z` (`DQ-I04`).
- Trap: job success time is not data freshness. The job can succeed and load yesterday's file again.
- Follow-up: which timestamp do you use, event time or load time?

**Validity**

- Plain: the value is in the allowed shape or list.
- Technical: status in `NEW, PAID, SHIPPED, CANCELLED`; amount is a decimal with 2 places; currency is `USD`.
- Why they ask: invalid values break downstream rules even when the row is complete.
- ShopLane: status `DONE` on `O-2003` is rejected.
- Trap: validity is not accuracy. `PAID` can be a valid status and still be the wrong status for that order.
- Follow-up: where is the allowed list stored?

**Referential integrity**

- Plain: a payment must point at an order that exists.
- Technical: every `fact_payments.order_id` matches `fact_orders.order_id`.
- Why they ask: orphan payments create revenue with no order, or orders with no cash.
- ShopLane: `P-8099` points at `O-9999`, which was never loaded. `DQ-B05` returns that payment.
- Trap: an inner join drops the orphan and makes the check pass.
- Follow-up: do you use a left join or `NOT EXISTS`?

Spoken line: "I name the dimension first, then the key, then the query that returns the bad rows."

### 1.2 ETL, ELT, and pipeline validation

**ETL vs ELT**

- Plain: ETL cleans the data before it lands in the warehouse. ELT lands the raw data first and cleans it inside the warehouse.
- Technical: extract, transform, load versus extract, load, transform.
- Testing change: ETL checks often sit on files and staging. ELT checks often sit on warehouse SQL.
- ShopLane does both: CSV is raw, staging is typed, facts are the warehouse tables.

**Source-to-target mapping**

- Plain: each source field has a named home and a rule.
- Technical: `orders.amount` becomes `fact_orders.amount_cents`; `order_ts` becomes `business_date` in `America/New_York`.
- Interview proof: show one mapping row and the query that checks it.
- Trap: mapping the column name and ignoring the transformation.

**Row-count reconciliation**

- Plain: count in, count rejected, count stored. Those three numbers must balance.
- Technical: `source_order_count = accepted_order_count + rejected_order_count`, and accepted count equals fact count for the batch.
- ShopLane clean batch: 3 source orders, 0 rejects, 3 fact orders.
- Trap: source count equals target count while the wrong rows were loaded. Always add a key check.

**Checksums and hashing**

- Plain: a fingerprint of the important values. If the fingerprint changes, some value changed.
- Technical: hash of `order_id|amount|status`, or a control total such as `SUM(amount_cents)`.
- Use: fast compare of a large extract. Then drill into the rows if the hash differs.
- Trap: a hash mismatch tells you something changed. It does not tell you which row.

**Schema drift**

- Plain: today's file is not the shape yesterday's job expects.
- Technical: a required column is missing, renamed, or a new column appeared.
- ShopLane: if `currency` is replaced by `discount_code`, the loader raises `schema drift` and does not load.
- Trap: loading by column position. A swapped column can pass a row count and corrupt amounts.

**Idempotency**

- Plain: running the same batch twice leaves the same result.
- Technical: reload deletes the business date, then inserts again. Fact count stays 3.
- Why they ask: retries are normal. A non-idempotent load doubles revenue.
- Trap: `INSERT` without a delete or merge key.

**Late-arriving data**

- Plain: the payment shows up after the order day has closed.
- Technical: event time is earlier than arrival time. The row still belongs to the order.
- ShopLane: a payment `P-LATE` for `O-1001` can arrive on the next date and still match the order.
- Trap: dropping late rows because they missed the daily file window.

**Incremental vs full load**

- Plain: full load replaces the set. Incremental load adds only new or changed rows since the last watermark.
- Technical: full load is easier to reconcile. Incremental load must prove it did not miss updates or replay old rows.
- Checks: watermark moved forward; no duplicate keys; updated rows changed; deleted rows handled if the source sends deletes.
- Trap: incremental job re-reads yesterday and inserts again.

### 1.3 SQL for DQ automation

Use queries that **return the bad rows**. A query that returns only `OK` is hard to debug.

**`GROUP BY ... HAVING` for duplicates**

```sql
SELECT order_id, COUNT(*) AS cnt
FROM fact_orders
GROUP BY order_id
HAVING COUNT(*) > 1;
```

**`ROW_NUMBER` to keep one row and show the extras**

```sql
SELECT order_id, customer_id, rn
FROM (
  SELECT order_id, customer_id,
         ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_ts, customer_id) AS rn
  FROM raw_orders
) ranked
WHERE rn > 1;
```

**`LEAD` / `LAG` for SCD gaps and overlaps**

```sql
SELECT customer_id, effective_from, effective_to,
       LEAD(effective_from) OVER (PARTITION BY customer_id ORDER BY effective_from) AS next_from
FROM dim_customer;
```

If `effective_to` is earlier than `next_from`, there is a gap. If `effective_to` is later than `next_from`, there is an overlap. The mini project uses a self-join for the overlap check.

**CTEs**

```sql
WITH paid AS (
  SELECT order_id, amount_cents
  FROM fact_orders
  WHERE business_date = :business_date
    AND status IN ('PAID', 'SHIPPED')
)
SELECT SUM(amount_cents) AS order_cents FROM paid;
```

A CTE names the business filter once so the recon query stays readable.

**`EXCEPT`**

```sql
SELECT order_id FROM raw_orders WHERE order_id IS NOT NULL
EXCEPT
SELECT order_id FROM fact_orders;
```

`EXCEPT` returns source keys missing from the target. It ignores duplicate counts, so pair it with a duplicate check. Oracle uses `MINUS` for the same idea.

**`COALESCE` and nulls**

```sql
WHERE customer_id IS NULL
-- not: WHERE customer_id = NULL

SELECT COALESCE(SUM(amount_cents), 0) FROM fact_orders;
```

`NULL = NULL` is unknown. `COUNT(customer_id)` skips nulls. `COUNT(*)` counts rows.

**Date and timezone edges**

ShopLane stores `O-1002` as `2026-03-14T03:30:00Z`. In `America/New_York` that is `2026-03-13 23:30`. The business date is `2026-03-13`. A check that uses the UTC date puts the order on the wrong day and breaks the daily total.

**Partition pruning**

Filter the partition column first:

```sql
WHERE business_date = :business_date
```

Do not wrap the partition column in a function if the warehouse needs the raw column to prune. Check one day in CI. Run the full history only when the incident needs it.

Traps:

- `SELECT *` in a recon check
- comparing floats for money
- inner join on a referential check
- no filter on a billion-row fact table

### 1.4 Python for DQ automation

**Read the source in its real format**

- CSV: `csv.DictReader`, keep values as text until you validate them.
- JSON: require a list of records; reject a bare object if the contract says a list.
- Parquet: read with pandas, then turn nulls into `None`.
- Database: parameterized SQL, never string-format the business date into the query.

**Money**

```python
from decimal import Decimal

def amount_to_cents(value: str) -> int:
    cents = Decimal(value) * 100
    if cents != cents.to_integral_value():
        raise ValueError("more than 2 decimal places")
    return int(cents)
```

`25.50` becomes `2550`. `abc` fails. Float `0.1 + 0.2` is the wrong tool for cash.

**pytest shape**

- One behavior per test.
- Fixture loads the batch.
- Assert the rule id and a sample key, such as `P-8099`.
- Parametrize amount cases.
- Clean batch expects zero findings. Dirty batch expects the known defects.

**Reusable checks**

`dq/checks.py` returns findings: `rule_id`, `message`, `sample`. Tests and the CLI use the same functions. Rules that change, such as allowed status and freshness hours, live in `config/rules.json`.

**Edge cases to always mention**

- empty file
- header only
- null key
- duplicate key
- bad decimal
- timezone boundary
- extra column
- rerun of the same batch

### 1.5 Automation and CI/CD mindset

- Separate rules from code. Status lists and SLA hours belong in config.
- Separate test data from test logic. Clean and dirty folders are the fixtures.
- Log the rule id, the business date, and a sample key.
- Fail the pipeline with a non-zero exit code. `python3 -m dq.run --data data/dirty` exits 1.
- Mock a clock or a file reader in a unit test. Use a real SQLite load for the integration check.
- Catch silent corruption: counts match, sums do not; job succeeded, `loaded_at` is stale; schema changed, job still wrote rows.

CI order that is safe:

1. Unit tests for parsing and cents.
2. Load the clean fixture and expect pass.
3. Load the dirty fixture and expect the known rule ids.
4. Publish the findings. Do not publish a green badge if the dirty fixture passed.

---

## 2. Mini project

### Business story

ShopLane receives daily order and payment files. Finance uses paid and shipped orders for revenue. A payment can arrive late. Customer tier is stored as SCD Type 2 history. The business day is `America/New_York`, even when the timestamp is UTC.

### Schemas

| Table | Grain | Role |
| --- | --- | --- |
| `raw_orders` | one source row, duplicates allowed | landing |
| `raw_payments` | one source payment row | landing |
| `reject_orders` | one rejected order | quarantine |
| `stg_orders` | `order_id` | typed orders |
| `stg_payments` | `payment_id` | typed payments |
| `dim_customer` | `customer_sk` | SCD Type 2 |
| `fact_orders` | `order_id` | warehouse orders |
| `fact_payments` | `payment_id` | warehouse payments |
| `batch_control` | `batch_id` | counts, load time, observed columns |
| `daily_revenue` | `business_date` | anomaly baseline |

### Clean sample

| order_id | UTC timestamp | New York business date | amount |
| --- | --- | --- | --- |
| O-1001 | 2026-03-13T15:00:00Z | 2026-03-13 | 25.50 |
| O-1002 | 2026-03-14T03:30:00Z | 2026-03-13 | 40.00 |
| O-1003 | 2026-03-13T18:10:00Z | 2026-03-13 | 10.00 |

Paid total: `2550 + 4000 + 1000 = 7550` cents, which is `75.50`.

### Dirty sample

| Record | Defect | Rule |
| --- | --- | --- |
| O-2001 twice | duplicate key | DQ-I01 |
| O-2002 blank customer | completeness | DQ-I06 |
| O-2003 status DONE | validity | DQ-I06 |
| O-2004 amount abc | type | DQ-I06 |
| O-2005 50.00 vs payment 45.00 | accuracy | DQ-I02 |
| O-2006 empty items | nested JSON | DQ-I06 |
| P-8099 order O-9999 | referential integrity | DQ-B05 |
| C-01 history overlap | SCD Type 2 | DQ-A03 |
| C-02 two current rows | SCD Type 2 | DQ-A03 |
| revenue 7550 vs history 1000 | anomaly | DQ-A05 |

### Folder structure

```text
mini_project/
  config/rules.json
  data/clean/
  data/dirty/
  dq/readers.py
  dq/pipeline.py
  dq/checks.py
  dq/run.py
  sql/schema.sql
  sql/checks.sql
  tests/
```

### Working check examples

Row-count balance:

```python
assert check_row_counts(clean_conn, "2026-03-13") == []
```

Orphan payment:

```sql
SELECT p.payment_id, p.order_id
FROM fact_payments p
LEFT JOIN fact_orders o ON o.order_id = p.order_id
WHERE o.order_id IS NULL;
```

Revenue:

```sql
SELECT SUM(o.amount_cents) AS order_cents,
       SUM(p.amount_cents) AS payment_cents
FROM fact_orders o
JOIN fact_payments p ON p.order_id = o.order_id
WHERE o.business_date = :business_date
  AND o.status IN ('PAID', 'SHIPPED');
```

On the dirty batch this returns `7550` and `7050`.

---

## 3. Walkthrough: basics to advanced

### Basics

Goal: prove the batch landed.

1. Count source, rejects, and facts.
2. Required fact fields are not null.
3. `order_id` is unique.
4. Amount converts to cents.
5. Every payment on the business date matches an order.

Clean result: 3 orders, 3 payments, no findings.  
Dirty result: `P-8099` fails the referential check. `O-2002` and `O-2004` sit in `reject_orders`.

Say: "I start with counts and keys. If the keys are wrong, the totals will waste time."

### Intermediate

Goal: prove the business rules.

1. Window function finds the second `O-2001`.
2. Paid order cents equal payment cents.
3. Status is in the allowed list.
4. `loaded_at` is inside 24 hours.
5. `O-1002` stays on `2026-03-13`.
6. pytest parametrizes `25.50`, `40.00`, and `10.00`.
7. Reloading the clean batch leaves 3 fact orders.

Say: "Counts can match and the money can still be wrong. I reconcile the sum with the same status filter on both sides."

### Advanced

Goal: prove history, drift, and safe operation.

1. Schema drift stops the load when `currency` disappears.
2. A late payment still matches its order.
3. SCD Type 2: one current row, no overlapping dates. Adjacent dates `effective_to = next effective_from` are valid.
4. JSON `items` must be a non-empty list with positive `qty`.
5. Revenue more than 50% away from the recent average is an anomaly, not an automatic defect. It is a signal to investigate.
6. SQL checks filter `business_date`.
7. CI runs clean and dirty fixtures. Dirty data must fail.

Say: "Advanced checks protect the cases that a row count cannot see: history, late data, schema change, and a rerun."

---

## 4. High-yield interview Q&A

Each answer has a short spoken version and the proof.

### Conceptual

**Q1. Explain data quality in one minute.**  
Short: Data quality means the data is complete, correct, unique, consistent, timely, valid, and linked to the right parent record. I automate those rules and keep the failing rows.  
Proof: ShopLane clean batch passes. Dirty batch fails duplicate, revenue, orphan payment, and SCD checks.

**Q2. Completeness vs accuracy?**  
Short: Completeness asks whether the value is there. Accuracy asks whether the value is right.  
Example: `O-2002` is incomplete because `customer_id` is blank. `O-2005` is complete and inaccurate because the payment is `45.00` against an order of `50.00`.

**Q3. Validity vs accuracy?**  
Short: Validity checks the allowed list or format. Accuracy checks the true business value.  
Example: `DONE` is invalid. `PAID` is valid and can still be wrong.

**Q4. ETL vs ELT?**  
Short: ETL transforms before load. ELT loads raw data and transforms in the warehouse. I test the layer where the rule is applied.  
Follow-up: where do you quarantine bad rows?

**Q5. Full load vs incremental load?**  
Short: Full load replaces the dataset. Incremental load applies changes since the watermark. Incremental tests must prove no missed update and no replayed insert.  
Follow-up: what is your watermark column?

**Q6. Why can row counts match and the load still be wrong?**  
Short: The same number of rows can contain the wrong keys, duplicate keys, or wrong amounts.  
Proof: compare keys with `EXCEPT`, then compare `SUM(amount_cents)`.

**Q7. What is idempotency?**  
Short: A second run of the same batch does not change the result.  
Proof: reload clean data; fact count stays 3.

**Q8. SCD Type 1 vs Type 2?**  
Short: Type 1 overwrites the old value. Type 2 closes the old row and inserts a new version.  
Proof: C-01 bronze ends on `2026-03-01` and gold starts on `2026-03-01`. Only one row has `is_current = 1`.

**Q9. Why store money as cents or Decimal?**  
Short: Binary floats cannot represent every decimal amount exactly. Cents keep `25.50` as `2550`.  
Follow-up: how do you handle more than 2 decimal places? Reject them.

**Q10. What do you automate first?**  
Short: Stable, high-risk checks: keys, nulls, row balance, referential integrity, and control totals.  
Follow-up: what stays manual? A new rule whose expected result is still being agreed.

### Live SQL

**Q11. Find duplicate orders.**  
Use `GROUP BY order_id HAVING COUNT(*) > 1`, or `ROW_NUMBER()` when you also need the extra row's values.

**Q12. Find payments with no order.**  
Left join payments to orders and keep `order_id IS NULL` on the order side. Do not inner join.

**Q13. Find source orders missing from the fact table.**  
`SELECT order_id FROM raw_orders EXCEPT SELECT order_id FROM fact_orders`, then remove known rejects.

**Q14. Reconcile revenue for one day.**  
Filter both sides to the business date and paid statuses, then compare sums. Return the two sums when they differ.

**Q15. Find the current customer tier.**  
`WHERE customer_id = :id AND is_current = 1`. Also check that this query returns one row.

**Q16. Why did `WHERE customer_id = NULL` return nothing?**  
Because `= NULL` is unknown. Use `IS NULL`.

**Q17. Write a freshness check.**  
Compare `as_of` with `batch_control.loaded_at`. Fail when the age is greater than 24 hours.

### Live Python

**Q18. Write a null-safe amount check.**  
Reject blank, reject non-decimal, convert with `Decimal`, store cents.

**Q19. How do you structure a DQ test?**  
Load fixture, run one check, assert rule id and sample key. Clean fixture expects `[]`.

**Q20. How do you pass the business date into SQL?**  
Use a bound parameter, `:business_date`. Do not concatenate the date into the SQL string.

**Q21. What should the CLI return?**  
`0` when there are no findings, `1` when any rule fails, and print each rule id with a sample.

### Debugging scenarios

**Q22. Counts match, revenue totals are off.**  
Symptom: 3 orders and 3 payments, finance total differs.  
Check: sum cents with the paid-status filter; list orders whose payment amount differs; look for a duplicate that replaced a missing row.  
ShopLane dirty case: order `50.00`, payment `45.00`, difference `5.00`.  
Prevention: control total on every batch, not only row count.

**Q23. Pipeline passed, dashboard shows stale data.**  
Symptom: job status success, dashboard date is yesterday.  
Check: `loaded_at`, source file timestamp, and whether the job reloaded the previous file.  
ShopLane: freshness uses `loaded_at` against the SLA, not the scheduler's success flag.  
Prevention: freshness rule in the same suite as the load.

**Q24. Timezone shift broke daily partitions.**  
Symptom: late-evening orders appear on the next UTC date. Daily revenue drops, next day rises.  
Check: convert `2026-03-14T03:30:00Z` to `America/New_York` and confirm business date `2026-03-13`.  
Prevention: store both UTC event time and business date; partition on business date.

**Q25. Rerun doubled the fact table.**  
Symptom: order count doubled after a retry.  
Check: load logic inserts without deleting the batch.  
Fix: delete or merge by business date and key, then reload. Re-run the uniqueness check.

**Q26. Schema change, job still green.**  
Symptom: `currency` renamed, amounts loaded into the wrong field.  
Check: compare observed header with the contract before insert.  
ShopLane: missing required column raises `schema drift` and stops the load.

**Q27. SCD current flag is wrong.**  
Symptom: customer join returns two tiers.  
Check: `GROUP BY customer_id HAVING COUNT(*) > 1` for `is_current = 1`, then the overlap self-join.  
Dirty proof: C-02 has two current rows; C-01 gold starts before bronze ends.

**Q28. Late payment was dropped.**  
Symptom: order exists, cash is missing from the day the payment arrived.  
Check: payment arrival date versus order date; confirm the referential check joins to the order key, not only to the same daily file.  
Prevention: accept late payments and reconcile them to the order.

### Follow-ups interviewers like

- What is the grain?
- Which timestamp is the business date?
- What do you do with rejected rows?
- How do you know the rerun is safe?
- Which check would you run first in production, and why?
- How do you keep this query cheap on a large table?

Weak answers to avoid:

- "I check the data."
- "Row count matched, so the load passed."
- "I use DISTINCT to remove duplicates" as the only duplicate strategy.
- "The job was green, so the dashboard is current."

---

## 5. One-page cheat sheet

- Dimensions: completeness, accuracy, uniqueness, consistency, timeliness, validity, referential integrity.
- Balance: source = accepted + rejected; accepted = fact count; then check keys.
- Money: `Decimal` or cents. ShopLane clean revenue is `7550` cents.
- Duplicates: `GROUP BY ... HAVING` or `ROW_NUMBER() ... rn > 1`.
- Orphans: left join, keep the missing parent.
- Nulls: `IS NULL`, `COALESCE`.
- Business date: `2026-03-14T03:30:00Z` is `2026-03-13` in New York.
- Freshness: compare `loaded_at` with the SLA.
- Idempotent reload: replace the batch, then count again.
- SCD2: one current row, no overlap, no gap unless the business allows a gap.
- Schema: check the header before load.
- CI: clean fixture passes, dirty fixture fails, exit code is non-zero on failure.
- Debug order: symptom, batch id, counts, keys, sums, rejects, logs, timezone, rerun.

Spoken close: "I would prove the keys, then the totals, then freshness and history. A green job is not the same as trusted data."
