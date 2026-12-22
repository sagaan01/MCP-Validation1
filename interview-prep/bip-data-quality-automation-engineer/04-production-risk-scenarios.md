# Production, DevOps, market risk, and incidents

This chapter covers the desired and plus skills on the BIP job description: Linux, CI/CD, production support, Splunk-style logs, and enough Market Risk, VaR, and FRTB to talk like someone who can work next to a risk team.

---

## Linux and the batch server

**Layman story.** The job does not run on your laptop. It runs as a user on a server, often from cron or a scheduler, with a small environment and a landing directory. You need to see what that user can see.

### Commands you should be comfortable describing

| Need | Command | What you learn |
| --- | --- | --- |
| Where am I | `pwd` | Whether the job started in the directory you think |
| Is the file there | `ls -l /data/inbound` | Name, size, owner, timestamp |
| Last log lines | `tail -n 200 /var/log/dq/trades.log` | The error at the end of the run |
| Find a run | `grep 2026-03-13 /var/log/dq/trades.log` | Every line for that business date |
| Disk full | `df -h` | A failed write because the volume is full |
| Who is using space | `du -sh /data/inbound/*` | A leftover extract filling the disk |
| Exit code | `echo $?` | Whether the last command failed |
| A long listing of a glob | `ls -l trades_20260313.csv` | Confirm the as-of file, not an old file |

### Permissions

The scheduler user needs read on the inbound file and write on the break and log directories. If you can run the script from your account and cron cannot, compare the user, the group, and the path. A file that is mode `600` owned by another user is invisible to the job. Do not chmod a production feed to `777` to get past a failure. Ask for the correct group grant.

### Cron

Cron does not load your shell profile. The virtualenv, `PATH`, and working directory must be set in the wrapper.

```bash
#!/usr/bin/env bash
set -euo pipefail
cd /opt/dq/trade-recon
source /opt/dq/trade-recon/.venv/bin/activate
python -m trade_recon --as-of-date "$1"
```

`set -euo pipefail` stops the wrapper when a command fails, when a variable is unset, or when a command in a pipeline fails. Then the scheduler sees the failure.

### What you say about logs on the box

"I tail the job log for the run_id, then I look at the file timestamp in the inbound directory. If the log says `row_count=0` and the file is missing, the control should have been `file_missing`, not a pass."

---

## CI/CD and operational automation

**Layman story.** CI is a gate that runs the same checks on the code every time someone changes it. CD is the path that puts a tested package where the scheduler can run it.

### A pipeline that fits this role

1. Install the pinned dependencies.
2. Lint and format check.
3. Unit tests, including reconciliation fixtures.
4. A contract test that reads a sample trade file and expects specific break rows.
5. Package the job.
6. Deploy to dev, then UAT, then production with a change record.
7. The first production run is watched. Rollback is the previous package plus a rerun of the as-of date.

### What you test in CI versus what you test in the nightly batch

| In CI | In the nightly batch |
| --- | --- |
| Code behavior on small fixtures | Real file and real mart |
| A known duplicate key fails the rule | Today's population |
| Decimal tie-out math | Today's amounts |
| Exit code behavior | Real exit code to the scheduler |

CI does not replace production reconciliation. It stops you from shipping a broken check.

### DevOps collaboration

Bring facts: package version, run_id, as-of date, first failing rule, sample keys, and whether a rerun is safe. Ask whether the deploy finished before the file arrived. Agree who reruns the job. Afterward, write the runbook step you wish you had.

### SRE habits that apply here

- The job has a defined success signal: exit 0 and a summary line with `failed_rules=0`.
- The job has a defined failure signal: exit 1 or a timeout.
- Alerts go to a channel a human owns. An alert that fires every night for a penny tolerance will be ignored. Tune severity.
- You can tell how long the job usually takes. A run that finishes in two seconds is suspicious.
- You keep the last good package so rollback is real.

---

## Splunk and log investigation

**Layman story.** Splunk is a search engine over logs. You use it to see whether tonight's failure is new or has been happening since Tuesday's release.

You can describe this even if the firm uses another tool.

### Fields you want in every log line

`timestamp`, `level`, `run_id`, `as_of_date`, `job_name`, `rule_id`, `status`, `row_count`, `break_count`.

### Investigation

1. Search the as-of date and `ERROR` or `BREAK`.
2. Group by `rule_id`.
3. Compare the count to the previous five business dates.
4. Open one failing event and read the sample key.
5. Tie `run_id` back to the scheduler and the file timestamp.
6. If the spike starts at a deploy time, include the package version in the incident note.

### Example SPL you can write on a board

```spl
index=risk sourcetype=dq_batch job_name=trade_recon as_of_date="2026-03-13"
| search status="fail" OR level="ERROR"
| stats count values(break_count) AS breaks by rule_id
| sort -count
```

### What a good log line looks like

```text
2026-03-14T01:12:04Z INFO run_id=8f2 as_of_date=2026-03-13 rule_id=R-POP-001 status=fail break_count=4 amount_difference=1200.00
```

### What a bad log line looks like

```text
something went wrong
```

Or a line that prints a connection string. Say you would redact secrets and keep the business key that an investigator needs.

---

## UAT and production implementation

**UAT goal.** Prove the job behaves on production-shaped data before it can stop an official batch.

Prepare:

- The rule list and severities.
- Fixture files with expected breaks.
- One full UAT business date with a tie-out to the legacy Excel check, so the business trusts the new control.
- The exit-code behavior, demonstrated once.
- The rerun behavior, demonstrated twice on the same date.
- The runbook and the support contact.

**Production first nights.** Watch file arrival, runtime, break counts, and whether the alert fired only for real fails. Compare the new check to the old manual check until the team agrees the manual check can stop.

**Evidence pack.** Rule results, break extract, code version, as-of date, and the name of the person who accepted any explained difference.

---

## Market risk, in language a data engineer can defend

### The business sentence

Market risk measures how much a trading book can lose because prices, rates, credit spreads, or volatilities move. The official number is only as good as the positions, the market data, and the mappings that went into it.

### Vocabulary

| Term | Meaning | Your control |
| --- | --- | --- |
| Trading book | Positions the firm intends to trade, not hold to maturity as banking-book loans | You reconcile the population the risk system says is in scope |
| COB / as-of | Close of business date the snapshot belongs to | File, stage, mart, and report share that date |
| Position | A holding in a product | One row per agreed grain, complete versus the trade source |
| Notional | The face amount used to scale exposure | Sum ties to the source, with sign and currency understood |
| Market value | The current value of the position | Separate from notional. Do not reconcile one against the other by accident |
| P&L | Profit and loss over a period | Tie to the finance feed. Explain new trades, amendments, and market moves as different buckets if the spec says so |
| Price / curve / surface | Market data the model uses | Completeness, stale date, and identifier mapping |
| Risk factor | A market item that can move the value | Unmapped trades are exceptions |
| Sensitivity | How value changes when one factor moves a defined amount | The sensitivity file has one row per position and factor the spec requires |
| VaR | A loss figure at a stated confidence over a stated horizon, given a method | You do not "test VaR" by re-implementing the model. You test the inputs and the stability of outputs when inputs are unchanged |
| Historical simulation | Apply past market moves to today's book | Today's book must be the official book |
| Parametric VaR | Variance-covariance style estimate | Sensitivities and correlations must be the approved ones |
| Monte Carlo VaR | Many simulated market paths | Same input-population rule |
| Backtesting | Compare predicted risk to actual P&L | A data break in P&L or positions makes the backtest noisy |
| FRTB | The Basel market-risk capital standard | Data for capital needs traceable positions, sensitivities, and risk-factor eligibility. Speak to completeness and lineage, not to a legal opinion |
| Standardized approach | A more formula-driven capital calculation | Still needs complete classified positions and sensitivities |
| Internal model approach | A firm model used for capital, under strict conditions | Data quality, P&L attribution, and risk-factor coverage become control topics |
| Official run | The number management and regulators may rely on | Fail closed |
| Indicative run | A preview | Same checks can warn, and the label must say indicative |

### A VaR movement investigation

The desk says VaR jumped. You do not start in the pricing library.

1. Did the official position population change? Count and notional by book versus yesterday and versus the trade source.
2. Did a book or a product drop out because of a failed reference join?
3. Did a rerun double a book?
4. Did market data fail to refresh, or refresh with the wrong date?
5. Did a mapping change send trades to a different risk factor?
6. Only then do you hand a clean input story to the quantitative team and ask whether the model or the market explains the rest.

**Sentence.** "A missing book explains a VaR move before a volatility story does. I prove the population first."

### FRTB, at the depth this interview needs

FRTB is the framework for market-risk capital. Firms care about whether the trades in scope are complete, whether sensitivities exist for the required risk factors, and whether those risk factors are eligible under the approach they use. A data-quality engineer supports that with population controls, mapping controls, and lineage from the official trade source to the sensitivity extract. You do not need to recite capital formulas. You need to refuse a silent drop of a desk from the in-scope population.

### P&L and sign errors

A sign flip on a large book can leave the absolute notional unchanged and still corrupt P&L and some sensitivities. Include a signed-sum control, not only an absolute-sum control, when the interface can carry direction.

---

## Incidents you can tell

Each one uses the same shape: symptom, evidence, cause, fix, prevention.

### 1. Header and detail disagree

**Symptom.** Control report shows count expected 10,000, actual 9,996, notional short 1,200.00.  
**Evidence.** Reject file has four rows, blank `book_id`, notional sum 1,200.00. Stage is short by the same amount. The mart matches stage.  
**Cause.** A parser change started rejecting null books and the header still counted raw records.  
**Fix.** Explain the break with the reject total. For the official run, restore a valid `book_id` or keep the trades out only if the business signs that population decision.  
**Prevention.** Landing rule for null `book_id`, and header equals accepted plus rejected, with both numbers on the report.

### 2. Duplicate trades after a retry

**Symptom.** Book equity notional is about twice Friday's file. VaR for that book jumps.  
**Evidence.** `COUNT(*)` is double `COUNT(DISTINCT trade_id)` for Friday. Scheduler shows two successful runs.  
**Cause.** The load inserts Friday again on retry. There is no delete or merge.  
**Fix.** Delete Friday's published rows and load once. Confirm the sum equals the file.  
**Prevention.** Idempotent load in one transaction. A test runs the job twice. The alert fires when `COUNT(*)` exceeds `COUNT(DISTINCT trade_id)`.

### 3. Job passes with zero rows

**Symptom.** Official status is green. The report is empty.  
**Evidence.** Log says `rows=0 status=pass` two seconds after start. Inbound directory has no file. Upstream extract failed.  
**Cause.** Empty input was treated as a valid empty population.  
**Fix.** Mark the official run failed. Do not publish an empty book.  
**Prevention.** Required-file check before any pass status. A sensor waits for the file and times out as a failure.

### 4. Identifiers do not match

**Symptom.** Almost every trade is "missing" even though counts match.  
**Evidence.** Source key `000184221` and target key `184221`. pandas dtype on one extract is integer.  
**Cause.** Leading zeros were dropped.  
**Fix.** Cast both sides to string with the original width, or stop inferring types. Rebuild the compare.  
**Prevention.** Contract dtypes on read. A fixture id with leading zeros is in the unit test.

### 5. Penny differences on every row

**Symptom.** Ten thousand amount breaks of about a cent.  
**Evidence.** Source column is decimal. Target column was loaded through a float. Differences are not random business errors. They are binary residue.  
**Cause.** Float conversion in the loader.  
**Fix.** Load decimal. Reconcile again. True breaks remain, penny noise disappears.  
**Prevention.** Database column is `DECIMAL`. Python uses `Decimal`. The test asserts `0.10 + 0.20`.

### 6. Left join hidden by a filter

**Symptom.** An investigator says the SQL shows no missing trades. The business still sees a hole in one book.  
**Evidence.** The query is a left join with `WHERE target.as_of_date = ...`, which drops unmatched source rows.  
**Cause.** The filter turned the left join into an inner join.  
**Fix.** Move the date predicate into the `ON` clause or filter the target in a subquery. Rerun the anti-join.  
**Prevention.** Code review checklist for outer-join filters. A test fixture contains one missing key and expects one result row.

### 7. Stale price file

**Symptom.** Positions tie, and VaR is still wrong versus the desk's expectation.  
**Evidence.** Position reconcile is clean. Price file `as_of_date` is the previous business day. A holiday calendar was not applied, so the job picked Thursday's file for Friday in a region that was open.  
**Cause.** Market-data date logic.  
**Fix.** Reload the correct price date and rerun the official risk job.  
**Prevention.** A timeliness rule on market data: the price as-of must equal the risk as-of unless an approved holiday rule says otherwise.

### 8. Mapping drop

**Symptom.** One product type vanishes from sensitivities.  
**Evidence.** Trades exist in `risk_position`. The sensitivity extract has no rows for `product_type = 'SWAP_OPT'`. The mapping table has no entry after a reference-data release.  
**Cause.** Inner join to the mapping table.  
**Fix.** Add the mapping through the reference-data process. Rebuild sensitivities.  
**Prevention.** A rule that counts in-scope trades with no risk factor. That count must be zero for an official run.

### 9. Sign convention

**Symptom.** Book notional ties on absolute value and P&L is the wrong direction.  
**Evidence.** Signed sum of the risk mart is the negative of the finance feed. Absolute sums match.  
**Cause.** A transform multiplied sells by the wrong sign.  
**Fix.** Correct the sign rule and reload the date.  
**Prevention.** Reconcile signed sums by book, not only absolute sums.

### 10. Schema drift

**Symptom.** The job fails with a key error, or worse, it reads the wrong column and produces quiet bad amounts.  
**Evidence.** The file header has `notional_usd` where yesterday's contract had `notional`.  
**Cause.** Upstream rename without a versioned interface.  
**Fix.** Stop the load. Agree the contract. Update the reader deliberately.  
**Prevention.** A schema contract check is the first rule. Unknown or missing columns fail the job.

### 11. Partial commit

**Symptom.** The job log ends in a traceback. Some books are loaded and some are not.  
**Evidence.** Row count is far below the file. Three of ten books are present. The database has no open transaction.  
**Cause.** The loader committed per book and died on book four.  
**Fix.** Delete the as-of date and reload the full file.  
**Prevention.** One transaction per as-of date, or a shadow partition that is published only after the controls pass.

### 12. Excel corruption of a sample

**Symptom.** UAT "passed" in Excel and failed in Python.  
**Evidence.** Excel shows scientific notation for a 16-digit trade id. The text file is intact.  
**Cause.** The UAT evidence was opened and saved in Excel.  
**Fix.** Compare using the raw file and the database, not the saved spreadsheet.  
**Prevention.** Break extracts for long ids stay text. The runbook says not to save the extract back over the source.

---

## How to talk about monitoring improvements

The JD asks you to find recurring issues and improve controls.

**Pattern.** Every Monday a penny break on FX rounding creates an alert. You sample a month, see the difference is always inside 0.01, and you separate that rule from the missing-key rule. The missing-key rule still pages. The rounding rule writes to the daily report and pages only if it exceeds tolerance.

**Pattern.** Rejects for null `book_id` happen every month-end. You show the count trend and ask the source team to fix the extract. Until they do, the control stays fail-closed for official runs. Automation does not mean weakening the rule.

---

## Runbook outline

Keep this in your head. It is a good "how do you support production" answer.

1. Job name, schedule, business purpose, official or indicative.
2. Inputs, outputs, and the as-of parameter.
3. Success and failure signals.
4. First checks: file present, log tail, last run_id, break summary.
5. How to rerun safely.
6. Who owns the feed, the job, and the risk number.
7. Where the evidence is stored and how long it is kept.

---

## A two-minute production answer

"I would take the as-of date and the run_id from the alert. I would confirm the input file time and the package version. I would read the first failing rule and the break count. I would trace counts and amounts from the file header to landing, stage, and the risk position. I would classify the difference as missing keys, duplicates, amount, sign, currency, timing, or a code defect. I would fix or reload only after I know whether the job is idempotent. Then I would add the case to the test fixtures and, if the same break keeps recurring, I would change the control or the feed so we are not diagnosing it by hand next month."
