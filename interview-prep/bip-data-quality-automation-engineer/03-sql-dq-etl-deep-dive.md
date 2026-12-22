# SQL, data quality, reconciliation, and batch

This chapter is the database side of the same job. If you can say a check in pandas, say it again in SQL.

---

## Layman story

The file is the truck. The stage table is the loading dock. The risk position table is the shelf the report reads. SQL is how you stand on the dock and count boxes without carrying every box back to your desk.

---

## SQL you must be able to write

Assume:

```text
stage_trades(as_of_date, trade_id, book_id, currency, quantity, notional, load_ts)
risk_position(as_of_date, trade_id, book_id, currency, quantity, notional)
trade_reject(as_of_date, trade_id, reason_code, notional)
```

`notional` is a decimal column in the database. Dates are real dates, not strings, in these examples.

### Population

```sql
SELECT COUNT(*) AS row_count,
       COUNT(trade_id) AS non_null_trade_ids,
       COUNT(DISTINCT trade_id) AS distinct_trade_ids,
       SUM(notional) AS notional_sum
FROM stage_trades
WHERE as_of_date = DATE '2026-03-13';
```

**What you say.** `COUNT(*)` counts rows. `COUNT(trade_id)` skips null trade ids. If those two differ, the key is missing on some rows. `COUNT(DISTINCT trade_id)` shows whether the key is unique. `SUM` skips null amounts, so a null notional can make the sum look short without a row-count break. I check null amounts as their own rule.

### Keys in source only

```sql
SELECT trade_id, book_id, notional
FROM stage_trades
WHERE as_of_date = DATE '2026-03-13'
  AND trade_id NOT IN (
        SELECT trade_id
        FROM risk_position
        WHERE as_of_date = DATE '2026-03-13'
          AND trade_id IS NOT NULL
      );
```

**Trap.** `NOT IN` with a null in the subquery returns no rows in SQL. That is why the subquery excludes nulls, and why I prefer `NOT EXISTS` or `EXCEPT`.

```sql
SELECT s.trade_id
FROM stage_trades s
WHERE s.as_of_date = DATE '2026-03-13'
  AND NOT EXISTS (
        SELECT 1
        FROM risk_position p
        WHERE p.as_of_date = s.as_of_date
          AND p.trade_id = s.trade_id
      );
```

```sql
SELECT trade_id FROM stage_trades WHERE as_of_date = DATE '2026-03-13'
EXCEPT
SELECT trade_id FROM risk_position WHERE as_of_date = DATE '2026-03-13';
```

`EXCEPT` removes duplicates from the result. If you need every duplicate source row, use `NOT EXISTS`.

### Full outer classification

```sql
SELECT
  COALESCE(s.as_of_date, p.as_of_date) AS as_of_date,
  COALESCE(s.trade_id, p.trade_id) AS trade_id,
  s.notional AS src_notional,
  p.notional AS tgt_notional,
  CASE
    WHEN s.trade_id IS NULL THEN 'unexpected_in_target'
    WHEN p.trade_id IS NULL THEN 'missing_in_target'
    WHEN ABS(s.notional - p.notional) > 0.01 THEN 'amount_break'
    ELSE 'matched'
  END AS break_class
FROM stage_trades s
FULL OUTER JOIN risk_position p
  ON s.as_of_date = p.as_of_date
 AND s.trade_id = p.trade_id
WHERE COALESCE(s.as_of_date, p.as_of_date) = DATE '2026-03-13';
```

If the engine has no `FULL OUTER JOIN`, union a left-only query and a right-only query, then add the matched amount query.

### Duplicates

```sql
SELECT trade_id, COUNT(*) AS row_count, SUM(notional) AS notional_sum
FROM stage_trades
WHERE as_of_date = DATE '2026-03-13'
GROUP BY trade_id
HAVING COUNT(*) > 1;
```

### Null and blank

```sql
SELECT trade_id, book_id, notional
FROM stage_trades
WHERE as_of_date = DATE '2026-03-13'
  AND (trade_id IS NULL OR book_id IS NULL OR notional IS NULL);
```

A blank string is not null. Also check `TRIM(book_id) = ''` if the column is text.

### Control total by book

```sql
SELECT
  COALESCE(s.book_id, p.book_id) AS book_id,
  COALESCE(s.src_notional, 0) AS src_notional,
  COALESCE(p.tgt_notional, 0) AS tgt_notional,
  COALESCE(s.src_notional, 0) - COALESCE(p.tgt_notional, 0) AS difference
FROM (
    SELECT book_id, SUM(notional) AS src_notional
    FROM stage_trades
    WHERE as_of_date = DATE '2026-03-13'
    GROUP BY book_id
) s
FULL OUTER JOIN (
    SELECT book_id, SUM(notional) AS tgt_notional
    FROM risk_position
    WHERE as_of_date = DATE '2026-03-13'
    GROUP BY book_id
) p ON s.book_id = p.book_id
WHERE ABS(COALESCE(s.src_notional, 0) - COALESCE(p.tgt_notional, 0)) > 0.01
   OR s.book_id IS NULL
   OR p.book_id IS NULL;
```

**Spoken point.** A book can match in total and still hide a missing trade if another trade is overstated by the same amount. Book totals are a fast screen. Key-level compare is the proof.

### Latest update per trade

```sql
SELECT trade_id, notional, update_ts
FROM (
    SELECT
      trade_id,
      notional,
      update_ts,
      ROW_NUMBER() OVER (
          PARTITION BY trade_id
          ORDER BY update_ts DESC, source_row_id DESC
      ) AS rn
    FROM trade_feed
    WHERE as_of_date = DATE '2026-03-13'
) ranked
WHERE rn = 1;
```

`RANK` can keep two rows tied on the same timestamp. `ROW_NUMBER` keeps one. Add a stable tie-breaker such as `source_row_id`.

### Rerun detection

```sql
SELECT as_of_date, COUNT(*) AS row_count, COUNT(DISTINCT trade_id) AS distinct_keys
FROM risk_position
WHERE as_of_date >= DATE '2026-03-09'
GROUP BY as_of_date
ORDER BY as_of_date;
```

If one date has twice the usual rows and `COUNT(*)` is double `COUNT(DISTINCT trade_id)`, suspect an append reload.

### Reject tie-out

```sql
SELECT reason_code, COUNT(*) AS rejected_rows, SUM(notional) AS rejected_notional
FROM trade_reject
WHERE as_of_date = DATE '2026-03-13'
GROUP BY reason_code;
```

Header count should equal loaded rows plus rejected rows, once you define whether the header counts raw records. Say the definition before you call a break unexplained.

### Window for day-over-day movement

```sql
SELECT
  book_id,
  as_of_date,
  notional_sum,
  LAG(notional_sum) OVER (PARTITION BY book_id ORDER BY as_of_date) AS prior_sum
FROM book_total;
```

A large move is a reasonableness check. It is not automatically a defect. A missing book, with a null current sum and a large prior sum, is a completeness defect.

---

## Join and NULL behavior, because this is where candidates fail

| Situation | Result |
| --- | --- |
| Inner join, key missing on one side | Row disappears |
| Left join, key missing on the right | Right-side columns are null |
| Join condition `s.trade_id = p.trade_id` when both are null | They do not match |
| `WHERE p.trade_id IS NULL` after a left join | Anti-join: source rows with no target |
| Filter on the right table in `WHERE` after a left join | Turns the left join back into an inner join |
| `SUM` of an empty set | Null, not zero. Wrap with `COALESCE` when you want a numeric total |
| `COUNT` of an empty set | Zero |

**The left-join filter bug.**

```sql
-- Wrong if you wanted to keep unmatched source rows:
SELECT s.trade_id
FROM stage_trades s
LEFT JOIN risk_position p
  ON s.trade_id = p.trade_id
WHERE p.as_of_date = DATE '2026-03-13';
```

Put `p.as_of_date = DATE '2026-03-13'` in the `ON` clause, or filter `p` in a subquery. In the `WHERE` clause, a condition on `p` drops the unmatched source rows.

---

## Data quality rule catalog

Use this catalog in design answers. Each rule has a grain, a severity, and evidence.

| ID | Rule | Grain | Severity on an official run |
| --- | --- | --- | --- |
| R-FILE-001 | Expected file exists and is non-empty | file | Fail |
| R-FILE-002 | File name date equals the as-of argument | file | Fail |
| R-SCH-001 | Required columns exist with agreed types | file or table | Fail |
| R-SCH-002 | No unexpected columns, or unexpected columns are allowed and ignored on purpose | file | Fail or warn, by contract |
| R-KEY-001 | Business key is not null | row | Fail |
| R-KEY-002 | Business key is unique | as-of + key | Fail |
| R-REF-001 | `book_id` exists in the book reference for that date | row | Fail |
| R-REF-002 | `currency` is an approved ISO code | row | Fail |
| R-AMT-001 | Notional is numeric and present | row | Fail |
| R-AMT-002 | Header sum equals detail sum | file | Fail |
| R-AMT-003 | Header count equals detail count | file | Fail |
| R-POP-001 | Every staged trade reaches `risk_position` | as-of + trade | Fail |
| R-POP-002 | Target has no unexpected trade | as-of + trade | Fail |
| R-AMT-004 | Matched notional difference within tolerance | as-of + trade | Fail outside tolerance |
| R-AMT-005 | Book-level notional ties | as-of + book | Fail if unexplained |
| R-SGN-001 | Sign convention matches the interface spec | row sample plus sum | Fail if the whole book is flipped |
| R-CCY-001 | Both sides use the same currency, or FX is an explicit column | row | Fail |
| R-TIME-001 | Data is for the requested as-of date | file | Fail |
| R-TIME-002 | File arrived before the official cutoff | file | Fail for official, warn for indicative |
| R-RSN-001 | Day-over-day notional move inside the agreed band, or a reason code exists | book | Warn, then investigate |
| R-REJ-001 | Reject count and reject sum are reported | file | Fail if rejects are hidden |
| R-RERUN-001 | Second run for the same as-of does not increase row count | as-of | Fail |
| R-MAP-001 | Product maps to a risk factor | row | Fail for in-scope official risk |
| R-PII-001 | Logs and break extracts follow the data policy | job | Fail the release if violated |

**Completeness** is R-FILE, R-KEY, R-POP.  
**Accuracy** is R-AMT against the source of truth.  
**Consistency** is the same total in the finance feed and the risk feed.  
**Uniqueness** is R-KEY-002.  
**Validity** is domain and type rules.  
**Timeliness** is R-TIME.  
**Integrity** is R-REF and R-MAP.

### Severity policy you can propose

- Official capital or official VaR: fail closed on population and key rules.
- Penny tolerance on matched amounts: fail only outside the documented rounding tolerance.
- Reasonableness bands: warn the first time, and fail if the move has no approved reason code by the official cutoff.
- Indicative intraday runs: the same checks can warn, and the report must say `indicative`.

Say the policy in one sentence so they see you will not block a batch for a cosmetic warning, and you will not let a missing trade through.

---

## Reconciliation method

**Layman story.** Two people count the same cash drawer. Reconciliation is the written explanation of any difference, down to the note that is missing.

**Steps.**

1. Same date, same population definition, same currency, same sign.
2. Control totals.
3. Key quality: nulls and duplicates.
4. Key completeness both directions.
5. Attribute and amount compare on the intersection.
6. Explain differences with rejects, filters, late rows, FX, or sign.
7. Open items stay open. Explained items cite the evidence.
8. Age the open items. A break that repeats for three days is a control gap, not a new surprise.

**Explained versus unexplained.**

| Difference | Explained when |
| --- | --- |
| Four rows in the reject file | Their keys and their notional sum equal the break |
| Cancelled trades absent from risk | The spec says cancelled trades are out of population, and the count of cancelled trades equals the gap |
| FX | The local amount times the agreed rate equals the USD amount within tolerance |
| Sign | Multiplying one side by `-1` ties, and the spec confirms the convention |
| Timing | The missing trade is in the next file with the prior business date, and the restatement rule is documented |

If you cannot show that evidence, the break stays unexplained. Do not close it because the difference is small.

---

## ETL, ELT, and batch processing

### Spoken definitions

**ETL.** Extract from the source, transform in a processing engine, load the result. You test the transform rules and the loaded result.

**ELT.** Extract and load raw data into the platform, then transform with SQL or the platform's engine. You test the raw landing and the transformed table. Landing checks catch a bad file before a model runs.

**Batch.** A defined set of data, usually one business date, processed as a job with a start, an end, and dependencies.

### What you test at each boundary

| Boundary | Tests |
| --- | --- |
| Source extract | Row count versus source system, watermark, no partial file |
| Landing | Schema, header totals, encoding, as-of date |
| Staging | Types, trims, rejects, duplicate keys |
| Conformed | Reference data matches, currency standardized |
| Published mart | Population and amounts tie to staging after documented filters |
| Report | Report total equals the mart. The report did not drop a book in the BI filter |

### Load patterns

**Full snapshot for one as-of date.** Delete that date and insert the new set in one transaction. Test: run twice, count stays constant, values match the second file.

**Incremental by watermark.** The watermark is the last `update_ts` successfully loaded. Test: a row with an older timestamp is not skipped forever if it was late. Test: a failed job does not advance the watermark. Test: an update to an existing trade changes the row instead of inserting a second one.

**CDC.** Insert, update, delete. Test all three. A delete that never reaches the mart leaves a stale position in VaR.

**Late arriving fact.** A trade for Friday arrives Monday. The business rule might restate Friday or book it Monday. Your check must implement the rule you were given, and the test must include one late row.

**Dependency.** If the calendar or the book reference is late, the trade job should wait or fail with `upstream_not_ready`. A success with zero reference matches is a bad result.

### Idempotency

**Layman story.** Pressing the elevator button twice should not send two elevators. Running Friday's load twice should not create Friday twice.

Implementation options:

- `DELETE FROM risk_position WHERE as_of_date = :as_of` then insert, in one transaction.
- `MERGE` on `(as_of_date, trade_id)`.
- Partition swap: load a shadow partition, check it, then swap.

Test: execute the job twice. `COUNT(*)` and `SUM(notional)` match the source once. `dq_break` for that date reflects the latest run, not a mixture of both.

### Transaction and restart

If the job fails after inserting half the rows and the transaction committed, a restart that inserts again will duplicate. You look for a partial as-of date: books A and B present, book C absent, row count far below the file. The recovery is to delete that as-of date and reload, or to continue from a staging partition that was not published.

Say this clearly: "I check whether the failure happened before or after commit."

### Orchestration words

You can use these even if the JD does not name Airflow.

- **DAG:** tasks with dependencies.
- **Retry:** safe only if the task is idempotent.
- **Backfill:** rerun a range of business dates. Your date parameter must drive the run, not "today."
- **Sensor:** wait for a file. Time out as a failure. Do not proceed on an empty folder.
- **SLA:** the official VaR must exist by a clock time. The DQ job is on that path, so its runtime matters.

---

## Data investigation pattern

When a number is wrong, trace it backward.

```text
report total
  -> mart total
    -> published position
      -> stage
        -> landing file
          -> header
            -> source system extract
```

At each arrow, record count, distinct keys, and sum. The first arrow that changes the number is where you work. Do not start by rewriting the report.

**Example.** Report notional is 1,200 short. Mart is 1,200 short. Stage is 1,200 short. Landing detail is 1,200 short versus the header. The defect is in the file or the reject path, not in VaR.

---

## Performance and safety

- Filter on `as_of_date` before joins.
- Select the columns you need.
- Aggregate in the database when the table is large.
- Ask for a key on `(as_of_date, trade_id)` if the reconcile scans the whole history.
- Parameterize queries.
- Use a read-only role for investigations. Use a writer role only for the evidence tables the job owns.
- Do not run an unbounded `SELECT *` on a production mart during the batch window.

---

## Mini exercises to do on paper

1. Write the anti-join with `NOT EXISTS`.
2. Write the duplicate query.
3. Fix the left join that was turned into an inner join by a `WHERE` clause.
4. Write book-level totals with a full outer join.
5. Explain why `SUM` can hide null amounts.
6. Explain how you would prove a rerun duplicated Friday.
