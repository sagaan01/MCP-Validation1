# BIP Data Quality Automation Engineer — Handbook from Basics to Advanced

Company: BIP US  
Role: Data Quality Automation Engineer  
What you must be able to do: write Python and SQL that validate, reconcile, explain breaks, and fail a batch clearly.

This handbook starts at basic Python and SQL. Each concept is then used for a data-quality check. The running example is one financial-services batch for as-of date `2026-03-13`.

Run the lab while you read:

```bash
cd interview-prep/bip-dq-validation-handbook/lab
python3 -m pytest -q
python3 dq_lab.py
```

The lab files are `source_trades.csv`, `risk_positions.csv`, `trade_rejects.csv`, and `dirty_trades.csv`.

---

## How to study this handbook

1. Read Part 1 and type the Python examples.
2. Read Part 2 and write the SQL examples against the same trade keys.
3. Read Part 3 in order: basic validations, then reconciliation, then advanced batch controls.
4. Close the book and explain the `11000.00` break out loud.
5. Use Part 4 for interview answers.

Say this when the interview starts:

> I use Python to read the file, apply the rule, and write the broken keys. I use SQL to prove the same break in the database. I separate missing trades, extra trades, and amount differences, and I do not call a break explained until the reject file or another control accounts for it.

---

# Part 1. Python from basics to validation scripts

## 1.1 What a Python script is

Plain meaning: a script is a saved list of steps. The computer runs the steps from top to bottom.

For this job, the steps are: open the trade file, check each row, compare it with the risk extract, write the breaks, and return exit code `1` if the batch must stop.

```python
print("as-of date", "2026-03-13")
```

`print` shows a value. In a real job, the same value also goes to a log.

## 1.2 Variables and types

A variable is a name for a value.

```python
as_of_date = "2026-03-13"
trade_id = "T-1004"
notional = "15000.00"
row_count = 5
```

| Type | Example | Use in this job |
| --- | --- | --- |
| `str` | `"T-1004"` | Trade id, book, currency. Keep leading zeros. |
| `int` | `5` | Row counts |
| `Decimal` | `Decimal("15000.00")` | Money and notional |
| `bool` | `True` | Rule passed or failed |
| `None` | `None` | Missing value |

Trap: `float` is the wrong type for notional. `0.1 + 0.2` is not exactly `0.3`. Build money from text:

```python
from decimal import Decimal

notional = Decimal("250000.50")
```

The lab test `test_decimal_keeps_cents` locks this in. `T-1002` stays `250000.50`.

Interview line: "Identifiers stay strings. Notionals stay Decimal. Counts stay integers. I set the type when I read the file."

## 1.3 Decisions

```python
currency = "GBP"
allowed = {"USD", "EUR"}

if currency not in allowed:
    print("FAIL currency", currency)
else:
    print("PASS currency", currency)
```

In the dirty file, `T-1007` has currency `GBP`. The allowed list is `USD` and `EUR`, so the row fails validity.

Follow-up: where does the allowed list live? In config, not copied into five scripts.

## 1.4 Lists, dictionaries, and sets

A list keeps rows in order.

```python
trade_ids = ["T-1001", "T-1002", "T-1004"]
```

A dictionary stores one row by column name.

```python
trade = {
    "trade_id": "T-1004",
    "book_id": "BOOK-B",
    "notional": "15000.00",
}
print(trade["trade_id"])
```

A set answers "is this key present?" and removes duplicates for membership checks.

```python
source_keys = {"T-1001", "T-1002", "T-1003", "T-1004", "T-1005"}
target_keys = {"T-1001", "T-1002", "T-1003", "T-1005", "T-1099"}

missing_in_target = source_keys - target_keys
unexpected_in_target = target_keys - source_keys
```

Result in the lab:

- missing in target: `T-1004`
- unexpected in target: `T-1099`

Trap: a set hides how many times a duplicate appeared. Use a set to find missing keys. Use a count to prove duplicates.

## 1.5 Loops

```python
rows = [
    {"trade_id": "T-1001", "notional": "100000.00"},
    {"trade_id": "T-1004", "notional": "15000.00"},
]

total = Decimal("0")
for row in rows:
    total = total + Decimal(row["notional"])
print(total)
```

A validation script is usually a loop over rows, plus a second loop or a set compare across two files.

## 1.6 Functions

A function is a named check you can reuse and test.

```python
from decimal import Decimal, InvalidOperation

def to_decimal(value: str) -> Decimal:
    text = (value or "").strip()
    if text == "":
        raise ValueError("amount is missing")
    return Decimal(text)
```

`T-1006` in the dirty file has notional `N/A`. `Decimal("N/A")` raises `InvalidOperation`. The validation records `notional is not a decimal` and continues to the next row.

## 1.7 Reading a CSV

```python
import csv

with open("data/source_trades.csv", newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))

print(len(rows))          # 5
print(rows[0]["trade_id"])  # T-1001
```

`DictReader` uses the header. Read every value as text first. Convert notional only after the row is known to be present.

Basic profile of the clean source file:

| Measure | Result |
| --- | --- |
| Row count | 5 |
| Blank trade ids | 0 |
| Distinct trade ids | 5 |

Dirty file profile:

| Measure | Result |
| --- | --- |
| Row count | 6 |
| Blank trade ids | 1 |
| Distinct trade ids | 4 |

Six rows and four distinct keys means the file is not clean, even before you compare it with risk.

## 1.8 Conditions you will write on day one

```python
def invalid_reason(row, seen):
    trade_id = row["trade_id"].strip()
    if trade_id == "":
        return "missing trade_id"
    if trade_id in seen:
        return "duplicate trade_id"
    if row["currency"] not in {"USD", "EUR"}:
        return "currency not allowed"
    try:
        Decimal(row["notional"])
    except Exception:
        return "notional is not a decimal"
    return None
```

Dirty-file results from the lab:

| Trade | Reason |
| --- | --- |
| `T-1002` | duplicate trade_id |
| blank key | missing trade_id |
| `T-1006` | notional is not a decimal |
| `T-1007` | currency not allowed |

## 1.9 Errors, logs, and exit codes

```python
import logging
import sys

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("dq")

def main() -> int:
    try:
        rows = read_rows("data/source_trades.csv")
    except FileNotFoundError:
        log.error("source file missing")
        return 1
    log.info("rows=%s as_of=%s", len(rows), "2026-03-13")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

- Catch the error you expect, such as a missing file.
- Do not use a bare `except:` that hides the real failure.
- Log the as-of date and the count.
- Return `1` so the scheduler marks the job failed.

## 1.10 pandas for the same compare

pandas is useful when both extracts fit in memory.

```python
import pandas as pd

source = pd.read_csv("data/source_trades.csv", dtype=str)
target = pd.read_csv("data/risk_positions.csv", dtype=str)

merged = source.merge(
    target,
    on=["as_of_date", "trade_id"],
    how="outer",
    indicator=True,
    suffixes=("_src", "_tgt"),
)

missing = merged[merged["_merge"] == "left_only"]
extra = merged[merged["_merge"] == "right_only"]
matched = merged[merged["_merge"] == "both"]
```

Read the indicator as:

| `_merge` | Meaning |
| --- | --- |
| `left_only` | In source, missing in risk. Lab: `T-1004` |
| `right_only` | In risk, not in source. Lab: `T-1099` |
| `both` | Key matched. Then compare notional. Lab break: `T-1005` |

Trap: if `trade_id` is duplicated, the merge fans out and the amount total doubles. Check uniqueness before the merge.

Read ids as strings: `dtype=str`. Otherwise pandas may change a key.

## 1.11 pytest

A test locks the rule so a later edit cannot silently change the result.

```python
def test_difference_ties_out():
    recon = reconcile(source, target)
    assert recon["total_difference"] == "11000.00"
    assert recon["missing_in_target"] == ["T-1004"]
```

The lab has 6 tests. They check Decimal, the clean profile, dirty-file defects, the reconciliation split, the tie-out, and the SQL result.

## 1.12 Python interview drills

1. Read a CSV and count blank trade ids.
2. Convert notionals with `Decimal` and reject `N/A`.
3. Find keys in source and not in target with sets.
4. Outer-merge two extracts and split `left_only`, `right_only`, and amount breaks.
5. Write a pytest that fails if `T-1005` is not reported.

---

# Part 2. SQL from basics to validation queries

## 2.1 Tables, rows, and columns

Plain meaning: a table is a spreadsheet the database stores. A row is one trade. A column is one field, such as `notional`.

Lab tables:

- `source_trades`
- `risk_positions`
- `trade_rejects`

Grain: one row per `as_of_date` and `trade_id`.

## 2.2 SELECT and WHERE

```sql
SELECT trade_id, book_id, currency, notional
FROM source_trades
WHERE as_of_date = '2026-03-13'
  AND trade_id = 'T-1004';
```

Always filter the as-of date. A query without it can mix yesterday and today and invent a break.

## 2.3 NULL

`NULL` means missing. It is not zero and not blank text in a real database.

```sql
SELECT COUNT(*) AS row_count,
       COUNT(trade_id) AS non_null_trade_ids
FROM source_trades
WHERE as_of_date = '2026-03-13';
```

`COUNT(*)` counts rows. `COUNT(trade_id)` skips null keys. If the two counts differ, some trades have no id.

Wrong: `WHERE trade_id = NULL`  
Right: `WHERE trade_id IS NULL`

## 2.4 ORDER BY and DISTINCT

```sql
SELECT DISTINCT currency
FROM source_trades
WHERE as_of_date = '2026-03-13';
```

`DISTINCT` is for inspection. It is not a duplicate control. A duplicate control must report the repeated key.

## 2.5 JOIN

An inner join keeps only keys that exist on both sides.

```sql
SELECT s.trade_id, s.notional AS source_notional, r.notional AS risk_notional
FROM source_trades s
JOIN risk_positions r
  ON r.trade_id = s.trade_id
 AND r.as_of_date = s.as_of_date
WHERE s.as_of_date = '2026-03-13';
```

A left join keeps every source trade, even when risk has no match.

```sql
SELECT s.trade_id
FROM source_trades s
LEFT JOIN risk_positions r
  ON r.trade_id = s.trade_id
 AND r.as_of_date = s.as_of_date
WHERE s.as_of_date = '2026-03-13'
  AND r.trade_id IS NULL;
```

Lab result: `T-1004`.

Trap: an inner join drops `T-1004` and makes the missing trade invisible.

## 2.6 GROUP BY and HAVING

```sql
SELECT trade_id, COUNT(*) AS cnt
FROM source_trades
WHERE as_of_date = '2026-03-13'
GROUP BY trade_id
HAVING COUNT(*) > 1;
```

On the dirty file this returns `T-1002`.

`WHERE` filters rows before grouping. `HAVING` filters groups after counting.

## 2.7 Aggregates for a control total

```sql
SELECT COUNT(*) AS trade_count,
       COUNT(DISTINCT trade_id) AS distinct_trades,
       SUM(CAST(notional AS REAL)) AS notional_sum
FROM source_trades
WHERE as_of_date = '2026-03-13';
```

Clean source: 5 trades, 5 distinct keys. The Python lab total is `487000.50`. In production, sum a decimal column. The lab casts to real only because SQLite stores the sample as text.

`SUM` skips null notionals. A null amount can reduce the total while the row count still matches. Check null notionals as their own rule.

## 2.8 CASE

```sql
SELECT trade_id,
       CASE
         WHEN currency IN ('USD', 'EUR') THEN 'valid'
         ELSE 'invalid'
       END AS currency_check
FROM source_trades;
```

## 2.9 The SQL version of the lab break

Amount break on matched keys:

```sql
SELECT s.trade_id, s.notional AS source_notional, r.notional AS target_notional
FROM source_trades s
JOIN risk_positions r
  ON r.trade_id = s.trade_id
 AND r.as_of_date = s.as_of_date
WHERE s.as_of_date = '2026-03-13'
  AND s.notional <> r.notional;
```

Lab result: `T-1005`, source `42000.00`, risk `41000.00`.

The Python lab and this SQL check return the same missing key and the same amount break. In the interview, say you prove the break in both places.

## 2.10 SQL you add after the basics

Window duplicate:

```sql
SELECT trade_id, rn
FROM (
  SELECT trade_id,
         ROW_NUMBER() OVER (
           PARTITION BY as_of_date, trade_id
           ORDER BY trade_id
         ) AS rn
  FROM source_trades
) d
WHERE rn > 1;
```

Keys in source only:

```sql
SELECT trade_id FROM source_trades WHERE as_of_date = '2026-03-13'
EXCEPT
SELECT trade_id FROM risk_positions WHERE as_of_date = '2026-03-13';
```

Reject tie-out:

```sql
SELECT trade_id, reason_code, notional
FROM trade_rejects
WHERE as_of_date = '2026-03-13'
  AND trade_id = 'T-1004';
```

Lab reject: `T-1004`, reason `MISSING_RISK_FACTOR`, notional `15000.00`.

## 2.11 SQL interview drills

1. Count rows, non-null keys, and distinct keys for one as-of date.
2. Left join to find `T-1004`.
3. Inner join to find the `T-1005` amount break.
4. `GROUP BY ... HAVING` to find duplicate `T-1002` in the dirty file.
5. Explain why `SUM` can fall when a notional is null.

---

# Part 3. Data-quality validations, basic to advanced

## 3.1 The batch story

Every night the source system produces trades for one as-of date. The risk engine produces positions. Finance and risk use those positions. Your job is to prove the risk extract is complete and accurate, and to explain every difference.

```text
source trades -> validation -> risk positions -> VaR / exposure report
                     |
                     +-> reject file
```

Clean source notionals:

| Trade | Book | Currency | Notional |
| --- | --- | --- | --- |
| T-1001 | BOOK-A | USD | 100000.00 |
| T-1002 | BOOK-A | USD | 250000.50 |
| T-1003 | BOOK-B | EUR | 80000.00 |
| T-1004 | BOOK-B | USD | 15000.00 |
| T-1005 | BOOK-C | USD | 42000.00 |
| Total | | | 487000.50 |

Risk extract:

| Trade | Notional | What happened |
| --- | --- | --- |
| T-1001 | 100000.00 | Matched |
| T-1002 | 250000.50 | Matched |
| T-1003 | 80000.00 | Matched |
| T-1005 | 41000.00 | Amount break of 1000.00 |
| T-1099 | 5000.00 | In risk, not in source |
| Total | 476000.50 | |

`T-1004` is missing from risk. It is in the reject file with reason `MISSING_RISK_FACTOR`.

## 3.2 Basic validations

These checks look at one dataset.

| Check | Question | Lab example | Fail when |
| --- | --- | --- | --- |
| Completeness | Is the key present? | Blank trade id in dirty file | Key is null or blank |
| Uniqueness | Does the key appear once? | `T-1002` twice | `COUNT(*) > COUNT(DISTINCT trade_id)` |
| Validity | Is the value allowed? | `GBP` on `T-1007` | Currency outside `USD`, `EUR` |
| Type | Can the amount be read as money? | `N/A` on `T-1006` | Decimal conversion fails |
| Count | Did the expected population arrive? | Clean source has 5 rows | Count differs from the control |

Spoken answer: "I start with one file. I check the key, the duplicate count, the allowed values, and the amount type. A file that fails these checks is not ready for reconciliation."

## 3.3 Intermediate validations: reconciliation

Reconciliation compares two datasets at the same grain and as-of date.

Step 1. Compare counts. Both sides have 5 rows. Count alone says the extracts match. That conclusion is false.

Step 2. Compare keys.

- Missing in risk: `T-1004`
- Unexpected in risk: `T-1099`

Step 3. Compare amounts on matched keys.

- `T-1005`: source `42000.00`, risk `41000.00`, difference `1000.00`

Step 4. Compare totals.

- Source `487000.50`
- Risk `476000.50`
- Difference `11000.00`

Step 5. Rebuild the difference.

```text
missing T-1004          15000.00
+ amount break T-1005    1000.00
- unexpected T-1099      5000.00
=                       11000.00
```

The rebuilt difference equals the total difference. The arithmetic ties out.

Step 6. Explain each piece.

- `T-1004` is in `trade_rejects` for `15000.00`. The missing key is explained.
- `T-1099` is still unexpected. Find why risk created a trade the source file does not have.
- `T-1005` still differs by `1000.00`. The lab marks this break unexplained.

Spoken answer: "The counts both equal 5, and the totals still differ by 11000.00. I split the difference into missing, extra, and matched amount breaks. The reject file explains T-1004. T-1005 and T-1099 stay open."

Tolerance: a rounding difference of `0.01` may be accepted if the control says so. A missing trade has zero tolerance. Do not hide `T-1004` inside a tolerance.

## 3.4 Completeness, accuracy, and the other dimensions

| Dimension | Plain meaning | Check in this batch |
| --- | --- | --- |
| Completeness | Every source trade that should reach risk is there | `T-1004` missing |
| Accuracy | The notional is the right notional | `T-1005` differs by `1000.00` |
| Uniqueness | One trade id once per as-of date | Dirty `T-1002` |
| Consistency | Source, risk, and reject agree | Reject notional equals source notional for `T-1004` |
| Validity | Currency and amount format are allowed | `GBP`, `N/A` |
| Timeliness | The extract is for the right as-of date and arrived on time | Filter `as_of_date = 2026-03-13` |
| Referential integrity | Book id exists in the book reference | `BOOK-Z` on `T-1099` needs a book check |

## 3.5 Advanced validations

### Schema and file contract

Check the header before reading amounts. Required columns: `as_of_date`, `trade_id`, `book_id`, `currency`, `notional`. A renamed `notional` column must fail the job. Loading by column position can put currency into the amount field.

### Reject handling

A rejected trade is not a silent drop. The source amount must equal accepted amount plus rejected amount.

```text
source 487000.50
risk accepted matched notionals + unexpected
reject T-1004 15000.00
```

If a trade is absent from risk and absent from rejects, the break is unexplained.

### Incremental loads and watermarks

An incremental job loads trades changed since the last successful run. Test that:

- the watermark moved forward
- an updated notional replaced the old notional
- yesterday's trades were not inserted again
- a late trade for `2026-03-13` still lands on that as-of date

### Idempotent rerun

If the risk load fails halfway and is rerun, the position table must not double. Reload by as-of date and trade id, then recount. After rerun, distinct trades and notionals must match the first successful result.

### Duplicate fan-out

If `T-1002` is duplicated in source and you join to risk, the matched amount can double. Uniqueness is a gate before reconciliation.

### Cross-currency totals

Do not add `USD` and `EUR` into one unexplained total unless the control is explicitly in one reporting currency. The lab keeps currency on the row. A production check reconciles within currency, then converts with the official rate if the report needs one total.

### Market risk impact

A missing trade can understate exposure and VaR. `T-1004` has notional `15000.00`. If that trade never reaches the risk engine, the risk number is short even though the job log says success. Completeness is a risk control.

VaR, in plain words, is an estimate of loss over a holding period at a confidence level. You do not need to derive the model in this interview. You do need to say which data error moves the input: missing position, wrong notional, wrong currency, stale as-of date.

FRTB is the market-risk capital framework. For this role, the practical point is the same: risk inputs must be complete, mapped, and tied out before the capital number is trusted.

### Thresholds and unexplained breaks

After rejects and known filters, any remaining difference stays open. The lab leaves `1000.00` on `T-1005` open. A dashboard that shows only the net `11000.00` hides the three separate causes.

### Performance

Filter `as_of_date` first. Reconcile one date in the nightly job. Do not pull the full trade history to the laptop for a daily control.

### Logging and production failure

A failed check writes:

- as-of date
- rule name
- trade id
- source value
- target value
- difference

Then it exits non-zero. Support can search the log for `T-1005` and see `1000.00`.

### pytest and CI

CI runs the lab tests on every change. A change that stops reporting `T-1004` must fail the build. The dirty file is a fixture: the suite expects those defects to be found.

### UAT and production

Before production, run the check on a known as-of date and keep the break report. After the fix for `T-1005`, rerun the same date and show the difference is now zero or newly explained. Document the cause, the fix, and the rerun evidence.

## 3.6 Investigation order

Use this order when a batch breaks:

1. Confirm as-of date, file name, and run id.
2. Count source, risk, and rejects.
3. Check blank keys and duplicates.
4. Find missing and extra trade ids.
5. Compare notionals on matched ids.
6. Rebuild the total difference from those pieces.
7. Tie missing keys to rejects.
8. Leave unexplained amount breaks open.
9. Read the job log for the failed step.
10. Rerun only after the cause is fixed, and prove the rerun did not duplicate rows.

---

# Part 4. Interview answers for the BIP role

## 4.1 Tell me about yourself for this role

> I automate data checks in Python and SQL. I compare source trades with the downstream extract, find missing keys, duplicates, and amount breaks, and write a report with the trade id and the difference. I use logs to see where the job failed, and I add tests so the check keeps catching the same defect. I am comfortable turning a manual Excel tie-out into a repeatable batch control.

## 4.2 How do you reconcile two datasets?

> I use the same as-of date and the same grain, trade id. I compare counts, then keys, then amounts on matched keys. I rebuild the total difference from missing, extra, and amount breaks. A reject explains a missing trade only when the trade id and the notional both match. Anything left is unexplained and the control fails.

## 4.3 Counts match. Why are you still investigating?

> In the sample, source and risk both have 5 rows. The totals are 487000.50 and 476000.50. T-1004 is missing, T-1099 is extra, and T-1005 is short by 1000.00. Equal counts hid three different defects.

## 4.4 Why Decimal?

> Notional has to tie to the cent. I build Decimal from the file text, such as Decimal("250000.50"). I do not use float for the control total.

## 4.5 Inner join or left join?

> For a missing-trade check I left join source to risk and keep rows where the risk trade id is null. An inner join would drop T-1004 and the check would pass incorrectly.

## 4.6 What do you automate first?

> The checks that protect the risk number every night: file arrival, schema, null keys, duplicates, source-to-risk key compare, notional tie-out, and reject tie-out. I add logging and a failing exit code so production support sees the break without opening the code.

## 4.7 A Python job failed. What do you do?

> I read the traceback and the last successful log line. I check whether the input file exists, whether the header changed, and whether a notional failed conversion. I reproduce with the same as-of date. After the fix, I rerun and confirm the break report and the exit code.

## 4.8 How does this connect to market risk?

> Risk measures use the position extract. If T-1004 never arrives, exposure is short by 15000.00. If T-1005 is short by 1000.00, the input is wrong even though the trade id exists. I treat completeness and notional accuracy as controls on the risk input.

## 4.9 Questions to practice

1. Write Python to find keys in source and not in risk.
2. Write the left join that returns `T-1004`.
3. Rebuild `11000.00` from the three break types.
4. What makes `T-1004` explained and `T-1005` unexplained?
5. Why must uniqueness run before the pandas merge?
6. What does an idempotent rerun protect?
7. Which check fails on currency `GBP`?
8. What do you log when `T-1006` has notional `N/A`?
9. Why is a green scheduler status not enough?
10. How would a missing trade affect VaR inputs?

## 4.10 Short answers

1. `set(source_ids) - set(risk_ids)`.
2. Left join source to risk on as-of date and trade id, where risk trade id is null.
3. `15000.00 + 1000.00 - 5000.00 = 11000.00`.
4. `T-1004` is in the reject file with the same notional. `T-1005` has no explaining record.
5. A duplicate key multiplies matched rows and doubles the amount.
6. It stops a retry from inserting the same trades twice.
7. The allowed-currency validity check.
8. As-of date, trade id, raw value `N/A`, and rule `notional is not a decimal`.
9. The job can finish and still load the wrong notional or drop a trade.
10. The missing position can understate exposure and the VaR input.

---

# Part 5. Cheat sheet

- Grain: `as_of_date` + `trade_id`.
- Types: string ids, `Decimal` notionals, integer counts.
- Basic gates: null key, duplicate key, currency, decimal amount, row count.
- Reconcile in this order: count, keys, matched amounts, totals, tie-out.
- Sample totals: source `487000.50`, risk `476000.50`, difference `11000.00`.
- Breaks: missing `T-1004` `15000.00`, amount `T-1005` `1000.00`, extra `T-1099` `5000.00`.
- Explained: `T-1004` via reject `MISSING_RISK_FACTOR`.
- Still open: `T-1005` and `T-1099`.
- SQL missing key: left join, risk key `IS NULL`.
- SQL duplicate: `GROUP BY trade_id HAVING COUNT(*) > 1`.
- pandas: outer merge, read `_merge`.
- Fail the job with exit code `1` and a log line that includes the trade id.
- Rerun must be idempotent.
- A missing or wrong position is a risk-input defect, not only a file defect.

Final spoken line: "Equal row counts are the start of the investigation. I prove the keys, rebuild the amount difference, and keep every unexplained trade open."
