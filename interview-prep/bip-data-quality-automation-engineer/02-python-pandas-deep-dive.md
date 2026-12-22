# Python and pandas deep dive

Use this chapter when the interviewer says "show me how you would code it." Every example is aimed at data-quality automation: files, amounts, keys, breaks, logs, and tests.

The runnable core is `examples/recon.py`. The tests in `examples/test_recon.py` show the style of proof you should mention.

---

## Layman story

A night batch drops a trade file on a server. A person used to open it in Excel and compare it to a database extract. You replace that person with a Python program that does the same comparison the same way every night, writes down the broken keys, and tells the scheduler whether the batch may continue.

---

## From basics to the level this job needs

### Names, types, and truth

Python names point at objects. `a = b` does not copy a list. If you append through `b`, `a` sees it. Copy a list of break rows with `rows.copy()` when you need an independent list. Copy a nested structure with `copy.deepcopy` only when you really have nested mutation.

| Type | Use in this job | Watch-out |
| --- | --- | --- |
| `int` | Counts | Fine for row counts |
| `Decimal` | Money, notional, VaR inputs | Construct from strings, not from floats |
| `float` | A ratio or a metric you do not tie to the penny | `0.1 + 0.2 != 0.3` |
| `str` | Trade ids, book ids, currency codes | Keep leading zeros. Do not let pandas infer them as ints |
| `date` | `as_of_date` | Do not compare a date to a datetime without converting |
| `None` | Missing | Use `is None`, not `== None` |
| `bool` | Rule pass or fail | Do not treat `""`, `0`, or `[]` as a valid amount |

**Spoken answer.** "Identifiers stay strings. Amounts stay Decimal. Counts stay int. I set those types at the boundary, when I read the file or the query, so the rest of the job cannot silently change them."

### Collections

- A **list** keeps order and allows duplicates. Use it for the break extract.
- A **tuple** is a fixed record or a dictionary key: `(as_of_date, trade_id)`.
- A **dict** maps a key to an amount. Good for control totals by book.
- A **set** gives fast membership. Keys in source but not in target are `set(src) - set(tgt)`.

```python
src_keys = {("2026-03-13", "T1"), ("2026-03-13", "T2")}
tgt_keys = {("2026-03-13", "T2")}
missing = sorted(src_keys - tgt_keys)
```

Sets do not keep order. Sort when you write evidence so the file is stable in tests.

**Duplicate surplus.** 10,000 rows and 9,970 distinct trade ids means 30 extra rows. It does not mean 30 bad keys. Some keys may repeat twice, some more. Always list the keys with `count > 1`.

### Control flow and functions

Write functions that return data rather than printing it. Printing is hard to test.

```python
def classify_count(expected: int, actual: int) -> dict:
    difference = expected - actual
    return {
        "expected": expected,
        "actual": actual,
        "difference": difference,
        "status": "pass" if difference == 0 else "fail",
    }
```

Default arguments must be immutable.

```python
def add_break(store: list[dict] | None = None) -> list[dict]:
    if store is None:
        store = []
    return store
```

The bug version uses `store=[]` in the signature. Every call then shares one list. That bug has shipped in real jobs. Say so if they ask.

### Exceptions

| Situation | What you do |
| --- | --- |
| File is not there | Log the path, raise `FileNotFoundError` or exit 1 with `file_missing` |
| Amount cell is `N/A` | Raise `ValueError` with the row number, or send the row to reject if the rule allows quarantine |
| Database timeout | Log, retry a small number of times with backoff, then fail. Do not retry a write that is not idempotent |
| A business rule fails | Do not raise immediately if you need to collect every broken key. Collect breaks, write them, then exit 1 |

```python
try:
    amount = Decimal(raw)
except (ArithmeticError, ValueError) as exc:
    raise ValueError(f"row {row_number} trade_id={trade_id} amount={raw!r}") from exc
```

`from exc` keeps the original cause. A bare `except:` also catches `KeyboardInterrupt` and hides bugs. Do not use it.

`else` on `try` runs when nothing was raised. `finally` runs either way and is where you close something you could not put in a `with`.

### Files

```python
from pathlib import Path

path = Path("/data/inbound") / f"trades_{as_of:%Y%m%d}.csv"
text = path.read_text(encoding="utf-8")
```

Always pass `encoding`. State what you do with a bad byte: fail the file. Do not skip the line and call the load complete.

For a huge file, iterate:

```python
import csv
with path.open(newline="", encoding="utf-8") as handle:
    reader = csv.DictReader(handle)
    for line_number, row in enumerate(reader, start=2):
        ...
```

`newline=""` is the csv module's rule. It handles Windows and Unix line endings correctly.

### Decimal

```python
from decimal import Decimal, ROUND_HALF_UP

notional = Decimal("1000.005").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
```

Build from `"1000.005"`, not from `1000.005` the float. The float is already dirty before Decimal sees it.

**Tolerance.** Compare a difference to a configured tolerance after both sides use the same scale. A missing key is not a tolerance problem.

### Dates

```python
from datetime import date

def parse_as_of(raw: str) -> date:
    return date.fromisoformat(raw)  # expects YYYY-MM-DD
```

If a feed sends `13-MAR-2026`, parse that explicitly. Do not let pandas guess. In a US and UK mixed environment, `03/04/2026` is a defect waiting to happen. Reject ambiguous formats.

The business date is an input. `date.today()` on a UTC server after 7 p.m. New York can be the next day. Official jobs take `--as-of-date`.

### Logging and exit codes

```python
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s run_id=%(run_id)s %(message)s",
)

logger = logging.getLogger("dq.trades")

def finish(failed: bool) -> None:
    sys.exit(1 if failed else 0)
```

Pass `run_id` with a `LoggerAdapter`, or include it in the message. The scheduler and Splunk need it.

Exit `0` means the controls passed. Exit `1` means a data control failed or the input was unusable. Exit `2` can mean usage errors, such as a missing argument. Document the codes in the runbook. Do not exit 0 after catching every exception.

### argparse and config

```python
import argparse
from datetime import date

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Reconcile trades to risk positions")
    parser.add_argument("--as-of-date", required=True, type=date.fromisoformat)
    parser.add_argument("--tolerance", default="0.01")
    return parser
```

Tolerances, paths, and severities belong in arguments or a config file. Changing a tolerance should not require a code edit buried in a function. The config change is still reviewed.

### Tests you should describe

```python
def test_four_missing_rows_and_amount():
    assert count_break(10000, 9996) == 4
    assert amount_break("2500000.50", "2498800.50") == Decimal("1200.00")
```

Also test:

- A duplicate key raises or returns a fail status before the amount compare.
- `"0.10"` and `"0.20"` sum to `Decimal("0.30")`.
- An empty file is a failure when a file is required.
- A difference of `0.01` passes a `0.01` tolerance, and `0.02` fails.

Say "I would parametrize those cases" if they ask how you avoid copy-paste tests.

### Other Python they may probe

| Topic | Answer in this job |
| --- | --- |
| Virtualenv | Each job has an isolated environment and a pinned `requirements.txt` so a laptop upgrade does not change pandas behavior |
| Type hints | On functions other people call: `as_of: date`, `notional: Decimal` |
| Dataclasses | A `Break` record with rule_id, key, expected, actual, difference |
| Generators | Yield rows from a file so you can count without a second copy of the file in memory |
| Decorators | A small `@timed` wrapper that logs duration. Do not hide retry logic where nobody can see it |
| Threading | Useful for waiting on IO. Not the first tool for a numeric tie-out |
| Multiprocessing | Possible for independent files. The database and the evidence write still need one owner |
| `requirements` vs lock | Pin versions you tested. A floating `pandas>=2` can change inference behavior |
| SQL injection | Pass parameters. Never build SQL with an f-string of user input |
| Secrets | Environment or a secret store. Not a password in the script, not a password in the log |
| `__main__` | The file can be imported by pytest without running the job |

---

## pandas, from the first read to the break file

### Read with a contract

```python
import pandas as pd
from decimal import Decimal

df = pd.read_csv(
    path,
    dtype={"trade_id": "string", "book_id": "string", "currency": "string", "notional": "string"},
    parse_dates=["as_of_date"],
    na_values=["", "NA", "N/A"],
    keep_default_na=True,
)
df["notional"] = df["notional"].map(lambda value: Decimal(value) if pd.notna(value) else None)
```

**Why `dtype` for ids.** A trade id `000123` read as an integer becomes `123`. The downstream key will not match. This is a classic production defect.

**Why notional stays out of float.** Read it as a string, then convert to Decimal. If you need vectorized float math for a non-financial ratio, isolate that column.

### Null checks

```python
null_keys = df.loc[df["trade_id"].isna(), ["as_of_date", "book_id", "notional"]]
```

Also decide what you do with whitespace: `df["trade_id"] = df["trade_id"].str.strip()`. Do that before the duplicate check, or `"T1"` and `"T1 "` look unique and then fail the join.

### Duplicates

```python
dup_mask = df.duplicated(["as_of_date", "trade_id"], keep=False)
dups = df.loc[dup_mask].sort_values(["trade_id"])
```

`keep="first"` hides the first copy. `keep=False` shows every row that participates in a duplicate. That is what an investigator needs.

### Grouped control totals

```python
by_book = (
    df.groupby("book_id", dropna=False)["notional"]
      .agg(row_count="size", notional_sum="sum")
      .reset_index()
)
```

`dropna=False` keeps a null book in the total. If you drop it, the book-level sum will not tie to the file sum, and you will hunt a ghost break.

### The outer merge

Run a uniqueness assert on both frames first.

```python
def assert_unique(df: pd.DataFrame, keys: list[str], name: str) -> None:
    if df.duplicated(keys).any():
        raise ValueError(f"{name} has duplicate keys: {keys}")
```

Then merge with `how="outer"` and `indicator=True`.

| `_merge` | Meaning |
| --- | --- |
| `left_only` | In source, missing in target |
| `right_only` | In target, not in source |
| `both` | Key matched. Compare amounts and attributes here |

**Fan-out.** If one source key matches two target rows, pandas repeats the source amount. The summed difference is nonsense. This is why the uniqueness check comes first.

**Indicator and suffixes.** Suffixes `_src` and `_tgt` keep columns readable. Do not merge twice and lose track of which notional is which.

### Comparing amounts

Decimal columns may not love `.gt` the way floats do. A safe pattern for a small break extract is to compute the difference in Python for matched rows, or convert both columns to Decimal and map a comparison. If you compare floats, document the tolerance and do not use float for the official penny tie-out.

```python
def money_breaks(matched: pd.DataFrame, tolerance: Decimal) -> pd.DataFrame:
    diffs = []
    for row in matched.itertuples(index=False):
        diff = Decimal(row.notional_src) - Decimal(row.notional_tgt)
        if abs(diff) > tolerance:
            diffs.append((row.trade_id, diff))
    return pd.DataFrame(diffs, columns=["trade_id", "difference"])
```

For large matched sets, aggregate in the database and bring back only the breaks. Say that. It shows judgment.

### Index alignment

```python
a = pd.Series([Decimal("10")], index=["T1"])
b = pd.Series([Decimal("3")], index=["T2"])
a - b  # both labels, with missing values
```

Subtracting Series aligns on the index. If the indexes differ, you get missing values rather than a row-by-row subtraction. After a merge, compare columns in the same frame, not two Series that might have different indexes.

### SettingWithCopy

```python
subset = df.loc[df["currency"].eq("USD")]
subset["notional"] = subset["notional"].map(some_function)  # may warn, may not write df
```

Use `df.loc[mask, "notional"] = ...` when you mean to update `df`. In an interview, say you avoid chained assignment because it can update a copy and leave the original frame unchanged.

### Chunks

```python
totals = {}
for chunk in pd.read_csv(path, dtype=str, chunksize=200_000):
    grouped = chunk.groupby("book_id")["notional"].apply(lambda s: sum(map(Decimal, s), Decimal("0")))
    for book, amount in grouped.items():
        totals[book] = totals.get(book, Decimal("0")) + amount
```

Say the memory reason. Also say the duplicate check across chunks needs a key store, not only a within-chunk check. A key can repeat in chunk 1 and chunk 4.

### What pandas should not do in this job

- It should not be the system of record. Write breaks to a table or a file.
- It should not hide rejected rows. Count them.
- It should not read production credentials from a notebook checked into git.
- It should not loop with `iterrows` over ten million rows when a database `GROUP BY` can do the work.

---

## A complete mini job you can describe

1. Parse `--as-of-date`.
2. Confirm the file path exists.
3. Read with string dtypes.
4. Fail on schema mismatch.
5. Strip ids. Parse dates. Parse Decimal amounts.
6. Write null-key rows to reject. If official mode, fail.
7. Write duplicate keys to reject. If official mode, fail.
8. Compare header count and header sum to the detail.
9. Outer-merge to the position extract on `as_of_date` and `trade_id`.
10. Write missing, extra, and amount breaks.
11. Log counts.
12. Exit 0 only if fail-severity rules are empty.

If they ask you to implement one piece on a whiteboard, implement steps 7 and 9. Those two separate people who have used pandas from people who have reconciled data.

---

## Traps and the line you say

| Trap | Line |
| --- | --- |
| Float money | "I parse notional from text into Decimal." |
| Inferred integer ids | "I force trade_id to string at read time." |
| Inner join only | "Inner join is the amount check. It is not the completeness check." |
| Shared default list | "I use None as the default and create the list inside the function." |
| Bare except | "I catch the conversion error, log the row, and fail or quarantine on purpose." |
| Green empty file | "A required file that is missing is a failed control, even if the row count is zero." |
| Merge then sum | "I prove the key is unique before I trust a merged sum." |

---

## Follow-up questions you should invite

- How would you test it?
- How would you run it for five business dates?
- What if the file has 50 million rows?
- What if two processes run the same date?
- What would you page a human for?

Answer the scale question this way: "I push the aggregation to SQL or I stream the file into key totals. I bring the break rows back, not the whole population, once the population is large."

Answer the double-run question this way: "The evidence write deletes existing rows for that `run`'s as-of date and rule, or it writes a new run_id and the report shows only the latest run. The position load itself is idempotent so two runs do not double the book."
