# AI-Powered ETL Automation Testing — training guide

This is a study guide for the roadmap:

1. Python for Automation and AI — 10 sessions
2. Pandas for Automation and AI — 2 sessions
3. PyTest for Automation — 1 session
4. PySpark for Automation — 6 sessions
5. AI, Agentic AI, RAG, LLM, Prompt Engineering — 8 sessions
6. AI-Powered End-to-End ETL Automation Framework — 6 sessions
7. Git, GitHub and CI/CD Pipeline — 2 sessions
8. ATS-Optimized CV Preparation — 1 session
9. Interview Preparation — 4 sessions
10. Online Test — 22 tests

The guide is original study material. It follows the public topic list for this kind of program: Python, Pandas, PyTest, PySpark, SQL and ETL checks, AI agents, RAG, Git, CI/CD, CV, and interviews. It is not a copy of any paid class notes or recordings.

## How to study

1. Read one module.
2. Answer the questions before you open the answer.
3. Run the live example for that module.
4. Change one input and predict the new result.
5. Finish with the 22 tests in Module 10.

## Live lab

The sample story is a customer warehouse load.

- Source file: `labs/data/source_customer.csv`
- Lookup: `labs/data/country_lookup.csv`
- Defective target: `labs/data/target_dim_customer.csv`
- Clean target: `labs/data/target_dim_customer_clean.csv`
- Mapping rules used by the RAG lab: `labs/knowledge/mapping_rules.md`

Known breaks in the defective target:

| Key | What is wrong |
| --- | --- |
| C004 | Present in source, missing in target |
| C007 | Present in target, missing in source |
| C001 | Two current rows |
| C002 | Blank status was not defaulted to ACTIVE |
| C003 | Email was not lowercased |
| C005 | Country lookup is United States instead of India |
| A104 | Fact balance 70.25 does not match source 75.25 |
| A105 | Fact row points to customer_sk 9999 |

Count check trap: source has 6 customers and the defective current target also has 6 customer ids. The counts match. The keys do not. C004 is missing and C007 is extra.

## Run the examples

```bash
cd training-guides/ai-powered-etl-automation-testing
python3 -m pip install -r labs/requirements.txt
python3 -m pytest tests/test_online_22.py -q
cd labs && python3 run_live_examples.py
```

Java 21 is required for the PySpark examples.

## Modules

| File | What it covers |
| --- | --- |
| `modules/01-python.md` | 10 Python sessions, Q&A, live functions |
| `modules/02-pandas.md` | Reconciliation, groupby, merge traps |
| `modules/03-pytest.md` | Fixtures, asserts, ETL test style |
| `modules/04-pyspark.md` | DataFrames, joins, duplicate and missing keys |
| `modules/05-ai-rag-agents.md` | LLM, prompt, RAG, agents, MCP, evaluation |
| `modules/06-etl-framework.md` | 29 ETL validations and the framework shape |
| `modules/07-git-cicd.md` | Git, GitHub, GitHub Actions, Jenkins |
| `modules/08-ats-cv.md` | ATS CV rules and a worked sample |
| `modules/09-interview.md` | Spoken answers, scenarios, mock rounds |
| `modules/10-online-tests.md` | 22 tests with answers |

## Answer shape to reuse

1. Name the business key and the grain.
2. Give the evidence: count, distinct keys, and the broken values.
3. Separate a missing key from a wrong value on a matched key.
4. Tie the break to a mapping rule, a lookup, a default, or a load rule.
5. Say what you would automate and what you would retest.
