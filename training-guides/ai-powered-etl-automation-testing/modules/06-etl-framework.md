# Module 6 — AI-Powered End-to-End ETL Automation Framework

6 sessions. Goal: run the warehouse checks from config, keep evidence, and let AI draft work around a deterministic core.

Live runner:

```bash
cd training-guides/ai-powered-etl-automation-testing/labs
python3 run_live_examples.py
```

Config sample: `labs/config/qa.yaml`  
Check code: `labs/etl_checks.py`

## Project story

A retail bank loads CRM customers into `dim_customer` and accounts into `fact_account`.

Source → lookup and transform → current dimension and fact → reports.

The defective target is the teaching load. The clean target is the proof that the dimension checks pass when the mapping is applied.

## Framework shape

```text
config/qa.yaml
data readers: CSV now; SQL Server, Snowflake, Databricks, S3 later
checks: one function per rule
runner: read config, run checks, write results
AI: retrieve mapping, draft cases and data, create defect from a failed result
reports: console now; HTML and Excel in a full build
CI: pytest on every pull request
```

Environments: DEV, QA, UAT, PROD. The YAML file chooses paths and rule values. Secrets stay in environment variables.

---

## Session 1 — Direct move and failure extract

Start with one table and one rule: `signup_date` moves unchanged.

Live result on both targets: direct move PASS.

### Questions and answers

**Q1. What is a direct move?**  
A. The source value is copied to the target with no transform. `signup_date` is a direct move in this lab.

**Q2. How do you test it?**  
A. Join on `customer_id` and compare the two values. Any difference is a break.

**Q3. What goes in the failure extract?**  
A. Business key, column, source value, target value, and batch date.

---

## Session 2 — All validations and a failure report

The public validation list for this program has 29 checks. Live results below are from the defective target unless noted.

| # | Validation | Live result on defective load | Evidence |
| --- | --- | --- | --- |
| 1 | Record count | FAIL | Counts are both 6, keys differ: missing C004, extra C007 |
| 2 | NULL value | FAIL | C002 status is blank |
| 3 | Duplicate record | FAIL | C001 has two current rows |
| 4 | Metadata | PASS | Expected columns are present |
| 5 | Direct move | PASS | signup_date matches on matched keys |
| 6 | Transformation rule | FAIL | C003 email is not lowercased |
| 7 | Lookup rule | FAIL | C005 country is United States, expected India |
| 8 | Default value | FAIL | C002 blank status was not set to ACTIVE |
| 9 | Derived column | PASS | full_name matches first + last |
| 10 | Mandatory field | FAIL | C002 status is blank |
| 11 | Data standardization | FAIL | C003 email is not lowercase |
| 12 | Email validation | FAIL | C003 email fails the lowercase pattern used by the lab |
| 13 | Date format | PASS | signup_date values are YYYY-MM-DD |
| 14 | Data type | PASS | credit_limit values parse as Decimal |
| 15 | Audit column | PASS | load_ts present and source_system is CRM |
| 16 | Business rule | PASS | No negative limit; INACTIVE C005 has 0.00 |
| 17 | Primary key | PASS | customer_sk values are unique |
| 18 | Foreign key | FAIL | A105 points to customer_sk 9999 |
| 19 | Referential integrity | FAIL | A105 has no current customer |
| 20 | Uniqueness | FAIL | Current customer_id C001 is not unique |
| 21 | Surrogate key | PASS | customer_sk values are numeric |
| 22 | DIM Type 1 | FAIL | Type 1 would keep one row; C001 has two |
| 23 | DIM Type 2 | PASS | History sample has one current row and closed prior rows |
| 24 | Fact table | FAIL | A104 balance 70.25 vs source 75.25; A105 extra |
| 25 | Fact and dim relationship | FAIL | A105 |
| 26 | Full load | FAIL | Same key swap as record count |
| 27 | Incremental load | PASS | New key C006 is present |
| 28 | Truncate and load | FAIL | Stale C007 remains and C004 is missing |
| 29 | CDC | PASS on this defective snapshot | C006 insert is present; deleted C004 is not current |

CDC note: the change file says C004 was deleted. The defective target already lacks C004, so this snapshot does not show a CDC leftover. On the clean target, C004 is still current, so the same CDC file would fail until the delete is applied.

Clean dimension proof: record count, null, duplicate, lookup, default, transform, full load, incremental, and truncate-load all PASS on `target_dim_customer_clean.csv`.

### Questions and answers for the 29 checks

**Q1. Record count.** Compare distinct source keys with distinct current target keys. Then compare the key sets. Equal counts can hide C004 and C007.

**Q2. NULL.** Treat blank text as missing. C002 status fails.

**Q3. Duplicate.** Count current `customer_id`. C001 fails.

**Q4. Metadata.** Compare column names and order expectations with the target header. A missing `load_ts` is a metadata break.

**Q5. Direct move.** `signup_date` must match exactly.

**Q6. Transformation.** Source email trimmed and lowercased must equal target email. C003 fails.

**Q7. Lookup.** `country_code` IN must become India. C005 fails.

**Q8. Default.** Blank source status must become ACTIVE. C002 fails.

**Q9. Derived.** `full_name` must equal first name, space, last name.

**Q10. Mandatory.** customer_id, email, country_name, status, and signup_date must be present on current rows.

**Q11. Standardization.** Email stored in one case, with no surrounding spaces.

**Q12. Email.** The value must look like a valid address after standardization.

**Q13. Date format.** `signup_date` must match `YYYY-MM-DD`.

**Q14. Data type.** `credit_limit` must parse as a decimal amount.

**Q15. Audit.** Every row needs `load_ts` and `source_system = CRM`.

**Q16. Business rule.** Credit limit cannot be negative. INACTIVE customers have limit 0.00 in this lab.

**Q17. Primary key.** `customer_sk` is unique and populated.

**Q18. Foreign key.** Fact `customer_sk` must exist on the dimension.

**Q19. Referential integrity.** The parent current row must exist for the child fact row.

**Q20. Uniqueness.** The business key is unique among current rows.

**Q21. Surrogate key.** The warehouse key is present, numeric, and stable for that version of the row.

**Q22. DIM Type 1.** A changed attribute overwrites the same row. History is not kept. One row per business key.

**Q23. DIM Type 2.** A tracked change closes the old row and inserts a new current row. One current row per key. Open end date is 9999-12-31.

**Q24. Fact table.** Grain is one row per account and as-of date. Balance must match source. A104 fails.

**Q25. Fact and dim relationship.** Every fact row joins to a current customer. Measures must not fan out.

**Q26. Full load.** After a full load, target current keys equal source keys.

**Q27. Incremental load.** New or changed keys since the watermark arrive. C006 is the new key and is present.

**Q28. Truncate and load.** The target is emptied and reloaded. A leftover C007 means truncate did not happen or the reload was partial.

**Q29. CDC.** Insert, update, and delete events must be reflected. An insert must appear. A delete must leave no current row.

---

## Session 3 — Multiple tables

Add `fact_account` and `country_lookup`.

Live fact breaks: A104 amount, A105 orphan.

### Questions and answers

**Q1. Why test the lookup table itself?**  
A. A missing UK row would fail every UK customer, even if the dimension job is fine.

**Q2. What is the fact grain?**  
A. `account_id` + `as_of_date`.

**Q3. Why can a fact amount fail when the dimension looks populated?**  
A. The key can join and the measure can still be wrong. A104 joins and still fails the balance check.

**Q4. How do you test two tables in one run?**  
A. The runner loops tables from config and writes one result per check per table.

---

## Session 4 — Config-driven framework

`labs/config/qa.yaml` holds environment, paths, and rule values.

### Questions and answers

**Q1. Why use YAML?**  
A. A tester can change a path or a default without editing check code.

**Q2. What belongs in `.env`?**  
A. Passwords, tokens, and connection secrets.

**Q3. What belongs in YAML?**  
A. Non-secret settings: environment name, file paths, default status, current flag.

**Q4. How do DEV, QA, UAT, and PROD differ?**  
A. Same checks, different connections and data. PROD is usually read-only for the tester.

**Q5. Why pin `requirements.txt`?**  
A. CI and the laptop install the same Pandas, PyTest, and PySpark versions.

---

## Session 5 — Logging, reports, and modular design

### Questions and answers

**Q1. What should an execution log contain?**  
A. Run id, environment, table, check, status, failed count, and duration.

**Q2. What is an HTML report for?**  
A. A readable pass/fail pack for the team.

**Q3. What is a failure summary Excel for?**  
A. One row per failed check, with count and owner.

**Q4. What is a detailed failure Excel for?**  
A. One row per failed key, with source and target values.

**Q5. What is a hybrid framework here?**  
A. Config chooses the checks. Code implements the rules. AI drafts new cases. PyTest runs the suite.

**Q6. Why keep readers separate from checks?**  
A. The same duplicate check can run on CSV today and Snowflake tomorrow.

---

## Session 6 — AI agents on top of the framework

Flow:

1. Chatbot receives "generate a status default test".
2. RAG retrieves the Default mapping section.
3. Test-case agent returns JSON for `default_value`.
4. Test-data agent proposes a blank status row.
5. Execution agent runs `default_value` on the target.
6. Defect agent writes the C002 evidence if the check fails.

### Questions and answers

**Q1. Who decides PASS or FAIL?**  
A. The check function, not the model.

**Q2. What does the defect agent write for the count failure?**  
A. Title `record_count failed`, keys `missing:C004` and `extra:C007`.

**Q3. When is no defect created?**  
A. When the check status is PASS.

**Q4. How does failure prediction help?**  
A. It ranks checks that failed in recent runs so review starts there.

**Q5. What is the live project outcome?**  
A. A framework that reads config, runs ETL checks, uses mapping retrieval for AI drafts, writes evidence, and runs in CI.

**Q6. What do you retest after a fix?**  
A. The failed check, the related key checks, and the clean-target regression.

**Q7. How do you explain a green job with bad data?**  
A. The load job can succeed and still write C004 out and C007 in. The validation suite is the control that catches it.

**Q8. What is the senior close?**  
A. "I automate the 29 rules at the grain of the business key. I keep AI on draft and explanation. I keep pass or fail on code I can rerun."

---

## SQL companion checks

```sql
-- missing current customers
SELECT s.customer_id
FROM source_customer s
LEFT JOIN dim_customer t
  ON t.customer_id = s.customer_id AND t.is_current = 'Y'
WHERE t.customer_id IS NULL;

-- duplicate current keys
SELECT customer_id, COUNT(*) AS current_count
FROM dim_customer
WHERE is_current = 'Y'
GROUP BY customer_id
HAVING COUNT(*) > 1;

-- lookup break
SELECT s.customer_id, l.country_name AS expected, t.country_name AS actual
FROM source_customer s
JOIN country_lookup l ON l.country_code = s.country_code
JOIN dim_customer t ON t.customer_id = s.customer_id AND t.is_current = 'Y'
WHERE l.country_name <> t.country_name;
```
