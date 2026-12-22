# INTERVIEW PREPARATION – Data Quality Automation Engineer

Company: BIP US Consulting  
Role: Data Quality Automation Engineer  
Domain: Financial services, with Market Risk, VaR, and FRTB as a plus  
Assumption: You already test data and pipelines. This role wants you to **write and own the Python** that finds breaks, explains them, and keeps running in production. Risk vocabulary can be learned on the job. The interview will still reward a candidate who can connect a bad file to a bad risk number.

Say this in the first two minutes:

> I build Python checks that compare files, databases, and upstream and downstream systems. I look for missing records, duplicates, bad amounts, and unexplained breaks. I use SQL to trace the flow, logs to find the failed step, and small automated tests so the check itself does not lie. In a risk batch, a quiet missing position can understate VaR, so I treat completeness and tie-out as controls, not as nice-to-have reports.

---

## 1. JD Executive Summary

BIP wants a hands-on engineer who can turn manual data checking into reliable automation inside a financial-services batch environment.

They will test whether you can:

- Write maintainable Python, not only explain it.
- Compare two datasets and explain a break in numbers.
- Use SQL and Python together to find root cause.
- Add logging, error handling, and tests.
- Work with DevOps and production support when a job fails.
- Talk about completeness, accuracy, duplicates, exceptions, and reconciliation without buzzwords.
- Optionally connect those checks to market-risk reporting.

They will not hire you for a slide on data quality dimensions. They will hire you if you can open a file, find the four missing trades, prove the amount break, and say what you would automate next.

---

## 2. 360° Skill Map

### A. Must-have, explicit

| Area | What the JD says | What you must show |
| --- | --- | --- |
| Python | Design, develop, test, and maintain scripts | Working code: read, compare, log, fail clearly, test |
| Validation | Automated data validation | Rules with pass, fail, and evidence |
| Reconciliation | Compare datasets and explain variances | Keys, amounts, counts, tolerances, tie-out |
| Exceptions | Identify exceptions | Reject file, break file, aging, owner |
| Files and databases | Files, databases, upstream and downstream | CSV, Excel, Parquet, SQL extracts |
| Defect types | Missing, duplicate, inconsistent, unexplained | A query or pandas check for each |
| Investigation | Python and SQL, trace the flow, root cause | Stage-by-stage tie-out |
| Batch | Batch-processing workflows | As-of date, rerun, idempotency, dependencies |
| Reporting | Checks and reporting for completeness and accuracy | A break report a production analyst can use |
| Troubleshooting | Logs and execution results | Read a traceback and a control-total line |
| Engineering habits | Error handling, logging, automated tests | pytest, logging module, no bare except |
| Delivery | UAT and production implementation | Evidence pack, rollback, runbook |
| Improvement | Recurring issues to monitoring and controls | Turn today's manual check into tomorrow's gate |

### B. Desired, still prepare fully

| Area | How deep to go |
| --- | --- |
| DevOps, SRE, CI/CD | Pipeline that lints and tests the check; you can explain deploy and rollback |
| Linux/Unix | Navigate logs, permissions, cron, exit codes, disk space |
| ETL/ELT, warehouse, batch | Full vs incremental, staging, watermark, reload |
| pandas | Merge, groupby, dtypes, nulls, chunks, the merge-explosion trap |
| pytest | Fixtures, parametrize, assert on breaks |
| Splunk or log tools | Search errors, count failures, tie a run id to a break |
| Market Risk, VaR, FRTB | Enough to know which data error moves a risk number |

### C. Hidden skills interviewers expect

- Business keys versus surrogate keys
- Control totals: count, amount, hash
- Decimal versus float
- Outer join and the `_merge` indicator
- NULL behavior in SQL joins and counts
- Inner join dropping unmatched keys
- Fan-out when the key is not unique
- Header versus detail
- As-of date, business date, run date
- Sign convention and currency
- Tolerance for rounding, and zero tolerance for a missing key
- Idempotent rerun
- Quarantine versus hard fail
- Data contract and schema drift
- Lineage across stages
- Secrets out of source code
- Exit code so the scheduler knows the job failed

### D. What separates levels

| Level | Sound |
| --- | --- |
| Junior | "I would use pandas to compare two files." |
| Mid | "I outer-merge on trade_id, split left-only and right-only, then compare amounts on matched keys with a Decimal tolerance." |
| Senior | "I separate a hard key break from a rounding break. I tie the amount difference to the reject file before I call it explained. The check writes a break table, a non-zero exit code, and a log line with run_id and as_of_date." |
| Lead | "I decide which checks block the risk batch and which checks alert. I track repeat breaks, automate the top manual investigations, and keep a runbook the support team can execute." |

This JD is a builder role. Lead the answer with the check you would write. Add the operating model after the technical proof.

---

## 3. Priority Matrix

| Priority | Topic | Why |
| --- | --- | --- |
| P0 | Python you can write on a whiteboard or laptop | The JD says strong hands-on Python |
| P0 | Reconciliation math and pandas merge | Core daily work |
| P0 | SQL for the same tie-out | They named SQL next to Python |
| P0 | DQ rules: missing, duplicate, null, type, domain, amount | Named defects |
| P0 | Logging, exceptions, pytest | They asked for maintainable code and automated tests |
| P0 | Root-cause sequence for a batch break | They will give a scenario |
| P1 | Batch, ETL/ELT, incremental reload, idempotency | Desired, and implied by batch workflows |
| P1 | Linux, cron, exit codes, CI | Desired DevOps |
| P1 | Splunk-style log investigation | Named tool |
| P1 | Control totals, tolerances, Decimal | Finance data will punish float |
| P2 | Market Risk, VaR, FRTB, P&L, positions | Plus, but a differentiator |
| P2 | Airflow-style orchestration concepts | Common batch platform even if unnamed |
| P3 | A specific warehouse product name | Not named; do not pretend they use one |

Study order for a tight prep window:

1. Reconciliation patterns and the project story.
2. Python and pandas, including the traps.
3. SQL equivalents.
4. pytest, logging, and failure handling.
5. Five production incidents told as symptom, evidence, cause, fix, prevention.
6. Risk vocabulary mapped to data checks.
7. Drill the question bank out loud.

---

## 4. How to speak an answer

Use this shape. It sounds experienced and it keeps you from rambling.

1. **Name the check.** "I would reconcile source to target on the business key."
2. **Say the evidence.** "I compare row counts, distinct keys, and the sum of notional."
3. **Say the split.** "Then I separate missing keys from amount breaks on matched keys."
4. **Prove the cause.** "I tie the difference to the reject file or the previous stage."
5. **Close the loop.** "The unexplained remainder stays open. The check fails the job. I add a regression test."

Words that belong in your answers: business key, control total, outer join, left-only, right-only, tolerance, Decimal, as-of date, reject, idempotent, exit code, run_id, slice, lineage.

---

## 5. End-to-end project story

Use this story. It matches the JD. Do not claim a client name.

**Business problem.** A market-risk batch builds official end-of-day positions and VaR. Analysts were comparing the trade file to the risk mart in Excel. Breaks were found late, and two people could explain the same break differently.

**Architecture.**

```
Trade file (CSV + header control totals)
  -> file landing check
  -> stage_trades
  -> position builder
  -> risk_position
  -> VaR engine
  -> official risk report
Side outputs: reject file, break table, run log
```

**Data flow.** Each row has `as_of_date`, `trade_id`, `book_id`, `product_type`, `currency`, `quantity`, and `notional`. The header has `record_count` and `notional_sum`. The risk mart is the downstream system of record for the report.

**Testing strategy.**

- File lands, name matches the as-of date, header parses, encoding is UTF-8.
- Header count equals detail count. Header sum equals detail sum of notional.
- `trade_id` is unique per as-of date. `book_id` exists on the book reference.
- Notional uses Decimal. Quantity is not null for products that require it.
- Stage row count equals accepted file rows. Reject rows are explicit.
- Every staged trade_id appears in `risk_position` for that as-of date.
- Sum of notional by book matches within the documented tolerance. Missing keys have zero tolerance.
- A rerun for the same as-of date replaces that date. It does not append a second copy.
- The job logs `run_id`, `as_of_date`, counts, and breaks. A break sets exit code 1.

**Defect.** After a parser change, four trades with a blank `book_id` went to the reject file. Header count was 10,000. Detail loaded 9,996. Notional was short by 1,200.00. VaR for that book moved. The first bad check was an inner join that hid the missing keys because they never reached the position table.

**Troubleshooting.** I compared header to detail, then detail to stage, then stage to position. The count break appeared between file and stage. The reject file had four rows and notional 1,200.00. That explained the amount. The fix was to fail the file when `book_id` is null for a new trade, and to publish the reject count on the control report. A pytest fixture now covers this file.

**Automation.** The manual Excel tie-out became one Python job. It writes `dq_break` with rule name, key, source value, target value, and difference. Splunk, or the scheduler log, alerts on exit code 1 and on the word `BREAK`.

**Result.** The batch stops before a silent VaR move. Support has a break file instead of a screenshot.

Tell it in under two minutes. If they ask for code, go to the pandas outer merge and the Decimal sum.

---

## 6. Technology-by-technology deep dive

The long form of each topic, with more code and SQL, is in:

- `02-python-pandas-deep-dive.md`
- `03-sql-dq-etl-deep-dive.md`
- `04-production-risk-scenarios.md`

This section is the spoken version of every topic on the JD. Do not skip one because it was marked "desired" or "plus."

### 6.1 Python for this job

**Layman story.** Python is the workshop tool. SQL is the warehouse clerk. You use Python when the work is a file, a rule, a report, a loop over business dates, or a check that must run every night without you.

**What you write.** A script with a clear entry point, configuration for paths and dates, functions that do one thing, logs, and a non-zero exit when the data fails the control.

**Technical points you must be able to code or explain.**

- `list`, `dict`, `set`, `tuple`, and why a set is the fast way to see keys only on the left.
- Comprehensions, but a plain loop when the next person must debug it at 7 a.m.
- Functions, `*args`, `**kwargs` only when they make a wrapper clearer.
- Exceptions: catch a specific error, log the context, re-raise or return a typed result. No bare `except:`.
- `try/except/else/finally`. `with` for files.
- `pathlib`, encoding, newline, and "do not use bare `open` without an encoding."
- `csv` when you need a streaming check. pandas when you need a columnar compare.
- `decimal.Decimal` for money and risk amounts. `float` for a threshold only when you accept binary noise.
- `datetime.date` versus timezone-aware timestamps. Batch logic keys off `as_of_date`, not "now" on the server if the server is UTC and the business date is New York.
- `argparse` for `--as-of-date` and `--config`.
- `logging` with `run_id` in every line. `print` is not an audit trail.
- Generators and `chunksize` so a large file does not load twice into memory.
- Type hints on public functions.
- Virtual environment and a pinned requirements file.
- Mutable default arguments. This bug shows up in interview coding screens.
- `==` versus `is`. Use `is` for `None` only.
- f-strings, and why you still parameterize SQL.
- `hashlib` to fingerprint a row when the business key is wide.
- Context managers if you open a database connection.

**Real snippet you should be able to walk through.**

```python
import logging
from decimal import Decimal
from pathlib import Path

log = logging.getLogger("dq")

def require_file(path: Path) -> None:
    if not path.is_file():
        log.error("input missing path=%s", path)
        raise FileNotFoundError(path)

def parse_amount(raw: str) -> Decimal:
    try:
        return Decimal(raw.strip())
    except Exception as exc:
        raise ValueError(f"bad amount: {raw!r}") from exc
```

**Interview trap.** They ask you to compare 0.1 + 0.2 to 0.3. In float, those are not equal. For notional, parse from strings into `Decimal`.

**Follow-ups.** How do you test this? How do you log a secret-free message? What exit code do you use?

### 6.2 pandas

**Layman story.** pandas is a table in memory with labels. It is excellent for a control that fits in memory. It will happily multiply your rows if the join key is duplicated, and it will hide that inside a bigger sum.

**Use it for.** Read, dtype control, null checks, duplicate keys, outer merge, groupby control totals, and a break extract.

**Be careful.** SettingWithCopy, merge fan-out, default `read_csv` dtypes, `NaN` not equal to `NaN`, index alignment on arithmetic, and `apply` row loops on millions of rows.

**Pattern you must say out loud.**

```python
merged = (
    source.merge(target, on=["as_of_date", "trade_id"], how="outer",
                 indicator=True, suffixes=("_src", "_tgt"))
)
missing = merged.loc[merged["_merge"].eq("left_only")]
extra = merged.loc[merged["_merge"].eq("right_only")]
both = merged.loc[merged["_merge"].eq("both")].copy()
both["notional_diff"] = both["notional_src"] - both["notional_tgt"]
amount_breaks = both.loc[both["notional_diff"].abs().gt(TOLERANCE)]
```

Before that merge, assert the key is unique on each side. If it is not, stop and report duplicates. Do not merge a dirty key and then interpret the amount difference.

**Chunking.** For a file larger than memory, aggregate each chunk to key totals, or stream with the `csv` module and store key sums in a dict or a database.

### 6.3 SQL

**Layman story.** SQL is how you prove the same break inside the database, close to the data, without waiting for a laptop extract.

You need, cold:

- `INNER`, `LEFT`, `FULL OUTER` joins
- Why `NULL = NULL` is unknown
- `COUNT(*)` versus `COUNT(column)` versus `COUNT(DISTINCT column)`
- `SUM` ignoring nulls
- `GROUP BY` and `HAVING`
- `EXCEPT` or `MINUS` for keys in source only
- Window functions: `ROW_NUMBER`, `LAG`, `SUM() OVER`
- `COALESCE`, `CAST`, `CASE`
- A reconciliation query that shows missing keys and amount diffs

**Canonical key check.**

```sql
SELECT s.trade_id
FROM stage_trades s
WHERE s.as_of_date = DATE '2026-03-13'
EXCEPT
SELECT p.trade_id
FROM risk_position p
WHERE p.as_of_date = DATE '2026-03-13';
```

**Duplicate check.**

```sql
SELECT trade_id, COUNT(*) AS row_count
FROM stage_trades
WHERE as_of_date = DATE '2026-03-13'
GROUP BY trade_id
HAVING COUNT(*) > 1;
```

**Amount check on matched keys.**

```sql
SELECT s.trade_id,
       s.notional AS src_notional,
       t.notional AS tgt_notional,
       s.notional - t.notional AS diff
FROM stage_trades s
JOIN risk_position t
  ON s.as_of_date = t.as_of_date
 AND s.trade_id = t.trade_id
WHERE s.as_of_date = DATE '2026-03-13'
  AND ABS(s.notional - t.notional) > 0.01;
```

**Trap.** An inner join never shows missing trades. Say that before you show the query. The amount query above is only for keys that exist on both sides. The `EXCEPT` query is the missing-key check.

### 6.4 Data quality controls

**Layman story.** Data quality is a set of promises about a dataset. A control is a check that the promise held for this run.

| Dimension | Promise | Check |
| --- | --- | --- |
| Completeness | Required data arrived | File present, count versus prior and versus header, mandatory fields not null |
| Accuracy | Values match the source of truth | Source-to-target amount and attribute compare |
| Consistency | The same fact agrees across systems | Book notional in finance file equals risk file |
| Uniqueness | The business key occurs once | Duplicate query |
| Validity | Value is in the allowed world | Currency in the currency list, product type in the domain |
| Timeliness | Data arrived for the right business date | `as_of_date` equals the expected date, file arrived before the cutoff |
| Integrity | Relationships hold | `book_id` exists in the book table |
| Reasonableness | The move is plausible | Notional did not jump 100x without a corporate action flag |

Also prepare:

- Conformity: dates are ISO, codes are uppercase, strings are trimmed.
- Reconciliation: two totals that should agree, do agree, or the difference is explained.
- Lineage: you can name the stage where the number changed.
- Schema drift: a new column, a dropped column, a type change.
- Quarantine: bad rows go to a reject table with a reason. Good rows can continue only if the control says partial load is allowed. For official risk, partial load is usually not allowed.
- Thresholds: a rounding tolerance can warn. A missing trade fails.
- Audit: who ran the check, when, on which `as_of_date`, with which code version.

**Rule design.**

```
rule_id: R-TRD-001
grain: as_of_date + trade_id
check: trade_id unique
severity: fail
evidence: the duplicate keys and their row counts
owner: trade-file feed
```

### 6.5 Reconciliation and breaks

**Layman story.** Reconciliation asks, "If these two piles are supposed to be the same money, where is the difference, and can I name every dollar of it?"

A break is unexplained until you tie it to a row, a reject, a timing difference, or an approved adjustment.

**Standard sequence.**

1. Confirm you are comparing the same `as_of_date`, the same population, and the same currency.
2. Compare control totals: count, distinct keys, sum of amount.
3. Stop if either side has duplicate keys. Fix the grain first.
4. Full outer compare on the business key.
5. Classify: missing in target, unexpected in target, attribute break, amount break inside tolerance, amount break outside tolerance.
6. Tie explained differences to rejects, filters, late rows, or sign flips.
7. Leave the remainder open. Write it to `dq_break`.
8. Fail the job if an open break is above the severity you agreed.

**Population traps.**

- Source includes cancelled trades and target excludes them. That is a filter, not a mystery, once you show the filter count.
- One side is in USD and the other is in local currency.
- One side uses signed notional and the other uses absolute notional.
- The header includes a trailer row that you also summed in the detail.
- Scientific notation or thousands separators changed a number on ingest.
- Leading zeros on an account id were dropped because the column was inferred as an integer.

**Materiality.** A 0.01 difference on a rounded price may be accepted. A missing trade_id is never accepted because of a small notional. Key completeness and amount tolerance are different controls.

### 6.6 Files, types, and schemas

Prepare concrete bugs:

- UTF-8 with a BOM, or a Latin-1 file read as UTF-8.
- CRLF versus LF changing a hash you did not need to hash on raw bytes.
- Excel turning a long trade id into a scientific-notation float.
- A date like `03/04/2026` meaning March or April depending on locale.
- `NULL`, `""`, `"NA"`, `"-"`, and `"0"` meaning different things. Only one of them is a real zero.
- Header row repeated in the middle of a concatenated file.
- Parquet type change from string to int.
- A column renamed upstream.

**Contract.** Before the compare, check column names, order if the file is positional, dtypes, and required fields. Fail with "schema drift" rather than a confusing amount break.

### 6.7 ETL, ELT, and batch

**Layman story.** ETL transforms data on the way into the warehouse. ELT loads it first and transforms inside the platform. Your checks sit on the boundaries: after extract, after stage, after the published table.

| Idea | What you say |
| --- | --- |
| Full load | Replace the whole dataset. Easy to test. Expensive. A bad file can wipe good history if you are not careful. |
| Incremental | Load only new or changed keys. You must test that old rows stayed put and new rows arrived once. |
| CDC | Changes captured from a log. Test inserts, updates, and deletes. |
| Watermark | The last successful high-water mark. A rerun that does not rewind the watermark can skip rows. A rerun that does not clear the target can duplicate them. |
| Idempotent reload | Running the same as-of date twice leaves one copy. `DELETE` that date then `INSERT`, or `MERGE` on the key. |
| Late data | A trade for yesterday arrives today. The rule must say whether you restate yesterday. |
| Staging | A landing table that still looks like the file. Perfect place for file-level controls before business rules. |
| Reject | Rows that failed a hard rule, with the reason preserved. |
| Dependency | Positions do not start because the calendar file is late. The DQ job should say "upstream not ready," not "zero rows, success." |
| Restart | Job failed halfway. You need to know whether the target transaction committed. |

**SCD, if they ask.** Type 1 overwrites. Type 2 keeps history with effective dates. For an official as-of position, you usually store a snapshot by `as_of_date`, which is simpler than SCD2 and easier to reconcile.

### 6.8 Automation engineering

The JD asks you to replace recurring manual work. Design the job like this:

```
config -> load -> validate schema -> control totals
       -> business rules -> reconcile downstream
       -> write evidence -> log summary -> exit 0 or 1
```

**Logging.** Include `run_id`, `as_of_date`, rule id, counts, and duration. Do not log full account numbers if the policy says not to. Do log the key you need to investigate.

**Error handling.** A data break is not always an exception. A missing file is an exception. A duplicate key is a failed control with evidence. Decide which is which, and be consistent.

**Tests.**

- Unit test the amount parser, the tolerance, and the break classifier.
- Fixture test a tiny source CSV, target CSV, and expected break file.
- A test that duplicate keys are reported before the amount compare.
- A test that the same as-of date rerun does not double the break table in your sample warehouse, or that your delete-then-insert is called.

**Reporting.** One summary row per rule: pass or fail, observed, expected, difference. One detail row per broken key. An analyst should not need to read code to see the four missing trades.

**Configuration.** Paths, dates, tolerances, and connection names live in config or environment. Code stays in git. Secrets stay in the platform secret store.

**Scheduling.** Cron or the enterprise scheduler passes `--as-of-date`. The script does not guess the date from the server clock unless that is the documented rule.

### 6.9 Linux, CI/CD, and production

**Linux you should be fluent with.**

- `pwd`, `ls -l`, `cd`, `find`, `du -sh`, `df -h`
- `grep -R`, `tail -n 200`, `less`
- pipes and exit codes: `echo $?`
- permissions: the job user must read the landing directory and write the break directory
- `chmod`, but do not make a secret file world-readable
- `cron` and the fact that cron has a tiny environment: set `PATH` and the virtualenv in the crontab or wrapper
- `nohup` only if you know who owns the process

**CI.** On every change: format, lint, unit tests. Fail the pipeline if tests fail. Pin dependency versions. A data check that is not tested will eventually accept a bad file because of a code bug.

**Production habits.**

- One run_id per execution.
- Write evidence before you exit.
- Make reruns safe.
- Page on failed controls that block official numbers.
- Keep a runbook: what the job is, what a failure looks like, first three commands, who owns the feed.
- UAT uses masked or sample production-shaped data. You compare UAT results to expected fixtures, then you watch the first production as-of dates more closely.
- Rollback is "deploy the previous package and rerun the as-of date," which only works if the job is idempotent.

### 6.10 Splunk and logs

You may not get a live Splunk instance in the interview. Speak the investigation.

- Index and sourcetype for the batch application.
- Search by `run_id` or `as_of_date`.
- Look for `ERROR`, `Traceback`, `BREAK`, and exit status.
- Count failures by rule id over 7 days.
- A spike in `R-TRD-001` after a release points at a code or feed change, not at random bad luck.
- Correlate scheduler start, file arrival, and job end. A job that "succeeds" in 2 seconds often did not see the file.

**Example search you can describe.**

```
index=risk sourcetype=dq_batch as_of_date=2026-03-13 (ERROR OR BREAK)
| stats count by rule_id, status
```

If they use another log tool, say the same investigation works in CloudWatch, ELK, or the scheduler log. The habit matters more than the product name.

### 6.11 Market risk, VaR, and FRTB

This is a plus. Learn it so you can talk to the business. Do not pretend you priced a book if you have not.

**Layman story.** Market risk asks how much money a book can lose because the market moves. The risk system needs the right positions, the right prices, and the right mappings. Your job is the data, not the pricing model.

| Term | Plain meaning | Data check you mention |
| --- | --- | --- |
| Position | What the firm holds | Every trade in the official population appears once |
| Book | The portfolio the desk owns | `book_id` is valid and not null |
| As-of / COB | The business close the number belongs to | File date, stage date, and report date agree |
| P&L | Profit and loss for the period | Sign convention, currency, and a tie-out to the finance P&L feed |
| Market data | Prices, curves, volatilities | Price file complete, stale price flagged, identifier maps |
| VaR | A loss estimate at a confidence level over a horizon | If positions are missing, VaR is not trustworthy |
| Historical VaR | Reprice today's book on past market moves | Position set must be the official one |
| Parametric VaR | Uses volatilities and correlations | Bad sensitivities or missing risk factors bias the number |
| Monte Carlo VaR | Simulated market paths | Same position completeness issue |
| Sensitivity / Greek | How P&L moves when one factor moves | Mapping from trade to risk factor must exist |
| FRTB | The market-risk capital framework | Standardized or internal-model data still needs complete trades, sensitivities, and approved classifications |
| Risk factor | The market item that drives the price | Unmapped product is a DQ exception |
| Official versus indicative | The number people are allowed to use | Official runs fail closed. Indicative runs can warn. |

**What you say if they go deep on FRTB.** FRTB raises the bar on data used for capital: positions, sensitivities, and risk-factor eligibility. I would not invent a capital number. I would make sure the sensitivity file is complete for the in-scope desks, that identifiers map to approved risk factors, and that a desk cannot silently drop out of the population.

**A strong sentence.** "I reconcile the trade population into the risk position before I look at VaR movement. If the population moved, the VaR movement is not a model story yet."

### 6.12 DevOps collaboration

You will sit with engineering and production support. Show that you can be specific.

- Bring the `run_id`, the as-of date, the rule, the break count, and a sample key.
- Separate a code defect, a feed defect, and an environment defect.
- Ask for the file arrival time and the package version.
- After the fix, rerun the same as-of date and show the control going green for the right reason.
- Write the permanent check so the bridge call does not happen again for the same pattern.

---

## 7. Scenario-based questions

Full speakable answers are in `04-production-risk-scenarios.md` and in the question bank. These five are the ones to memorize as stories.

### Scenario A – Header 10,000, detail 9,996, notional short 1,200

Count break is 4. Amount break is 1,200.00. I do not assume the four rows explain the money until I sum them. I find them on the reject file with blank `book_id`, and their notional sums to 1,200.00. The break is explained. For an official run I still fail the batch if those trades belong in the population. Prevention: a mandatory-field check at landing, and a reject total on the control report.

### Scenario B – Counts match, VaR moved, one book is doubled

Duplicate `trade_id` values on the source. A merge multiplied rows. Sum of notional is high for one book. I run the duplicate query first. The fix is to reject duplicate keys before the position build. I add a pytest case with two rows for one trade.

### Scenario C – Job green, zero rows

The file had not arrived. The script treated an empty directory as a valid empty population. That is a failed control: expected file missing. Exit code 1. The log should say `file_missing`, not `row_count=0 status=pass`.

### Scenario D – Yesterday's trades appear twice after a rerun

The load appended. It did not delete the as-of date first. The watermark also moved, so a second bug is waiting. I compare counts by `as_of_date` to history. The fix is an idempotent reload: delete that date in the same transaction as the insert, or merge on the key. I rerun twice in a test and expect one copy.

### Scenario E – Amounts off by pennies on every row

This can be float parsing or a real FX rounding difference. I check whether the difference is systematic and inside the agreed tolerance. If source used `Decimal` from the file and target used binary float, I fix the type. I do not raise the tolerance to hide a missing key.

---

## 8. SQL interview section

Work these until you can write them without notes.

1. Keys in source not in target, for one as-of date.
2. Keys in target not in source.
3. Duplicate business keys.
4. Null business keys.
5. Amount difference beyond 0.01 on matched keys.
6. Control total by book: source sum versus target sum.
7. Row count by as-of date for the last 5 business days, to see a rerun duplicate.
8. Latest row per trade using `ROW_NUMBER` when a feed sends updates.
9. A full outer join that classifies `missing_in_target`, `unexpected_in_target`, and `matched`.
10. Reject totals by reason code.

The full patterns, including the wrong query and the fix, are in `03-sql-dq-etl-deep-dive.md` and in the SQL question file.

**Performance sentence.** Filter on `as_of_date` first. Compare aggregates before you pull every column. Use the business key, and ask for an index or clustered key on `(as_of_date, trade_id)` if the explain plan shows a full scan on a large mart. Do not select star into pandas if the database can aggregate.

---

## 9. Automation section

When they say "how would you automate this manual check?", answer with a design, not a library list.

**Inputs.** Landing path, as-of date, source query or file, target query or file, tolerance config, run_id.

**Steps.**

1. Resolve the business date. Refuse to run official mode with a missing date.
2. Check the file or table exists and the schema matches the contract.
3. Load with explicit dtypes or Decimal.
4. Run uniqueness and null checks on the key.
5. Compute control totals.
6. Outer-compare to the downstream population.
7. Write summary and detail evidence.
8. Log one summary line.
9. Exit 0 only when no fail-severity rule failed.

**Tests.** Fixture files in git. Expected break CSV. Parametrized cases for missing key, duplicate key, penny difference, and empty file.

**What you stop doing.** You stop pasting results into Excel as the system of record. Excel can still be a way to look at a break extract.

**Libraries.** pandas for in-memory compares, the `csv` module for streaming, SQLAlchemy or the vendor driver for the database, pytest for tests, logging for operations. Great Expectations is worth naming as a rules runner if they ask. Also say you can implement the same controls directly when the platform should stay small and explicit.

---

## 10. Production troubleshooting sequence

Use this every time.

1. What was the expected business date and population?
2. Did the file or upstream job arrive, and when?
3. What package version and run_id executed?
4. What is the first stage where count or amount changed?
5. Are keys duplicated or null at that stage?
6. Which rules failed, and are the breaks explained by rejects, filters, currency, sign, or timing?
7. Did a rerun append?
8. What is the user impact: delayed report, wrong VaR, or a single non-official book?
9. Fix the data path or the code. Rerun the same date. Show the control.
10. Add the case to automated tests and the runbook.

---

## 11. Leadership and behavioral, kept practical

They may still ask how you work. Keep the stories technical.

**A difficult break.** Header and detail disagreed. I stopped the official publish, tied the difference to four rejected trades, and showed the desk the keys. We failed closed that day and added a landing rule the next day.

**Disagreement with a developer.** The developer wanted a warning on duplicate trades so the batch would stay green. I showed that duplicate notionals changed the book total. We failed the job on duplicate keys and let non-official reruns warn only in the dev environment.

**Tight deadline.** I automated the top three manual tie-outs first: file presence, key completeness, and notional by book. I left the long-tail attribute checks as a second release. I said that clearly.

**UAT.** I prepared expected fixtures, a list of rules, sample breaks, and the exit-code behavior. I sat with support for the first production date.

**Why this role.** I want to own the automation, not only file the defect. The work is practical Python, reconciliation, and production controls.

Do not spend the interview here unless they do. Offer one story, then return to the check.

---

## 12. Cross-technology questions

Be ready to combine topics in one answer.

- Python plus SQL: pandas for the file, SQL for the mart, same grain, same as-of date.
- Reconciliation plus VaR: population tie-out before you interpret a VaR move.
- pandas plus Decimal: amounts parsed in the converter, not after a float dtype.
- Batch plus idempotency: scheduler retry must be safe.
- Logging plus Splunk: the log line contains the fields you will search.
- pytest plus production defect: the incident becomes a fixture.
- Linux plus cron: a job that works in your shell and fails in cron is usually the environment.
- Schema drift plus CI: a contract test on a sample file fails the build when a column disappears.
- Reject file plus control total: rejected amount is part of the explanation, not a place to lose rows quietly.
- Access control plus data: the automation identity can read the feed and write breaks, and it cannot drop the mart.

---

## 13. Mock interview

Answer out loud. Then check the question bank for the full model answer. Score yourself on whether you named the grain, the evidence, and the next proof.

### Round 1 – Python and pandas (ask yourself 10)

1. Why `Decimal` for notional?
2. What does an outer merge indicator give you?
3. What happens if the join key is duplicated?
4. How do you read a CSV with a string trade id and a decimal notional?
5. What is a bare except, and why do you avoid it?
6. How do you log a failed rule?
7. How do you chunk a large file?
8. Where do tolerances live?
9. How do you test a reconciliation function?
10. What exit code do you use when the file is missing?

### Round 2 – SQL and reconciliation (ask yourself 10)

1. Write keys in source not in target.
2. Write a duplicate-key query.
3. Why does an inner join hide missing trades?
4. `COUNT(*)` versus `COUNT(trade_id)` when trade_id can be null.
5. How do you compare sums by book?
6. How do you find the latest update per trade?
7. What is a control total?
8. When is a penny difference acceptable?
9. How do you detect a double load after rerun?
10. How do you tie a reject file back to the header break?

### Round 3 – Batch, production, risk (ask yourself 10)

1. Define idempotent reload.
2. A job is green with zero rows. What do you check?
3. How do you use a run_id?
4. What belongs in the runbook?
5. What would you search in Splunk?
6. Why would missing trades make VaR untrustworthy?
7. What is an as-of date?
8. Full load versus incremental, in testing terms.
9. What do you do in UAT before production?
10. Which breaks fail the official batch, and which only warn?

Pass mark for yourself: you can answer 25 of 30 with a specific check, a number or a query shape, and a prevention step.

---

## 14. Gap analysis for this JD

**Strong match if you already have** data validation, SQL reconciliation, ETL testing, production defects, and clear communication.

**Build before the interview.**

- Write the outer-merge example from memory.
- Write the `EXCEPT` query from memory.
- Explain float versus Decimal with 0.1 and 0.2.
- Walk the header 10,000 versus detail 9,996 story without notes.
- Read a Python traceback and say the first line you would inspect.
- Describe an idempotent as-of reload.
- Define VaR in one sentence and name the data you would reconcile first.

**Critical gap if this is weak.** Hands-on Python. Close it by typing the examples in `examples/` and the exercises in the question bank, not by rereading definitions.

**Interview risk.** Vague answers such as "I would use a data quality tool" or "I would check the data." They want the key, the total, the break class, and the proof.

---

## 15. One-page cheat sheet

**Role in one line.** Python automation for financial-services data controls: validate, reconcile, explain breaks, log, test, and keep the batch safe.

**Grain.** `as_of_date` + business key. Say the grain before the query.

**Five totals.** File present, row count, distinct keys, amount sum, reject sum.

**Compare.** Outer join. Then missing, extra, and matched-amount difference.

**Types.** Decimal for money. String for identifiers. Date for the business date.

**Fail closed when.** File missing, schema drift, null key, duplicate key, unexplained amount, official population incomplete.

**Warn when.** Difference inside tolerance, late non-official attribute, a known and matched reject that is allowed for an indicative run.

**Rerun.** Delete or merge that as-of date. Run twice in test. Expect one copy.

**Logs.** `run_id`, `as_of_date`, `rule_id`, counts, status. Exit 1 on fail.

**Investigation.** Landing, then stage, then published, then report. Name the first stage that moved.

**Risk line.** Reconcile the position population before you explain a VaR change.

**Spoken close.** "I would show the broken keys, tie the amount to an explained source, leave anything unexplained open, and add the case to the automated test suite."

---

## 16. How to use the rest of this pack

| Document | Use |
| --- | --- |
| `02-python-pandas-deep-dive.md` | Code, traps, and speakable Python answers |
| `03-sql-dq-etl-deep-dive.md` | SQL, data-quality rules, ETL and batch |
| `04-production-risk-scenarios.md` | Linux, CI, Splunk, VaR/FRTB, incidents |
| `questions/00-INDEX.md` | Map of the practice bank |
| `questions/*.md` | More than 1,000 questions with answers, examples, and follow-ups |
| `examples/recon.py` | Functions you can run and extend |
| `examples/test_recon.py` | The kind of tests you should describe in the interview |

Practice method: read the deep dive for a topic, then answer 25 questions from that file out loud before you look at the answer. When you miss one, rewrite the answer in your own words and say it again.
