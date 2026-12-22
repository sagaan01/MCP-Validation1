# BIP Data Quality Automation Engineer — interview pack

This pack is for the BIP US role: a hands-on engineer who automates data validation, reconciliation, exception handling, and batch support with Python and SQL. Market risk, VaR, and FRTB are included because the job description lists them as a plus.

Assumption used throughout: you already test data and pipelines. The interview will ask you to write and defend the check, not only to name a data-quality dimension.

## How to study

1. Read `01-interview-preparation.md` once, out loud, including the project story and the cheat sheet.
2. Type the examples in `02-python-pandas-deep-dive.md` and `03-sql-dq-etl-deep-dive.md`. Do not only read them.
3. Tell the twelve incidents in `04-production-risk-scenarios.md` using symptom, evidence, cause, fix, and prevention.
4. Practice from `questions/`. Answer before you open the model answer. Start with `02-concepts.md`, `03-code-review.md`, and `05-spoken-answers.md`. Use `01-reconciliation-scenarios.md` as timed drills.
5. Run the sample tests:

```bash
cd interview-prep/bip-data-quality-automation-engineer
python3 -m pytest examples/test_recon.py -q
```

`examples/recon.py` is the small Decimal reconciliation core the tests lock in.

## What is in the pack

| File | Purpose |
| --- | --- |
| `01-interview-preparation.md` | JD breakdown, skill map, priorities, project story, spoken answers, mock rounds, gap list, cheat sheet |
| `02-python-pandas-deep-dive.md` | Python from types through logging, exit codes, and pandas merges |
| `03-sql-dq-etl-deep-dive.md` | SQL tie-outs, the rule catalog, reconciliation method, ETL and batch |
| `04-production-risk-scenarios.md` | Linux, CI, Splunk, UAT, VaR, FRTB, and twelve incidents |
| `questions/00-INDEX.md` | Map of the practice bank |
| `questions/*.md` | 1,104 questions, each with an answer, a real example, and a follow-up |
| `examples/recon.py` | Count, amount, tolerance, duplicate surplus, merge class, reject tie-out |
| `build_questions.py` | Regenerates the practice bank |
| `BIP-Data-Quality-Automation-Engineer-Interview-Pack.docx` | The same pack as one Word document, topic by topic |
| `build_docx.py` | Rebuilds the Word document |

## Question counts

| File | Questions |
| --- | ---: |
| `questions/01-reconciliation-scenarios.md` | 784 |
| `questions/02-concepts.md` | 130 |
| `questions/03-code-review.md` | 40 |
| `questions/04-numeric-drills.md` | 20 |
| `questions/05-spoken-answers.md` | 30 |
| `questions/06-glossary-practice.md` | 100 |
| **Total** | **1,104** |

Topics covered: Python, pandas, SQL, data-quality dimensions, reconciliation, files and schemas, ETL/ELT, batch and watermarks, idempotent reloads, pytest, logging, Linux, CI/CD, Splunk-style investigation, production support, and market risk (VaR, P&L, sensitivities, FRTB inputs).

## The answer shape to reuse

1. Name the grain and the business date.
2. Give the evidence: count, distinct keys, and signed amount.
3. Separate missing keys from amount breaks on matched keys.
4. Tie the difference to a reject, a filter, a sign, a currency, or a timing rule.
5. Leave anything unexplained open, fail the official job, and add a fixture.

Regenerate the bank after a content change with:

```bash
python3 build_questions.py
```
