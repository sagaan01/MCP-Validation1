# Module 9 — Interview Preparation

4 sessions. Goal: explain the roadmap as a tester who can run the check, defend the result, and talk about AI safely.

Assumption: the target role is ETL automation tester or senior data-quality automation engineer. The interviewer will ask you to explain a break with keys and values.

Say this in the first minute:

> I test warehouse loads by business key. I compare source and target, I separate a missing key from a wrong value, and I automate the rule in Python, Pandas, or PySpark with PyTest. I use AI to draft cases from the mapping, and I keep pass or fail on a check I can rerun.

---

## Session 1 — Project story and fundamentals

**Business problem.** Customer and account data must land correctly for reporting.

**Architecture.** CRM file → lookup and transform → `dim_customer` and `fact_account` → reports.

**Testing strategy.** Profile, key reconcile, mapping rules, SCD, fact, CDC, then regression in CI.

**Defects in the lab.** Missing C004, extra C007, duplicate C001, blank status C002, email C003, lookup C005, fact A104 and A105.

**Spoken project answer.**  
"In the lab project I load a customer source file, a country lookup, and a current dimension. I first prove the keys. Counts both showed 6, but C004 was missing and C007 was extra. Then I check mapping rules. C002 kept a blank status, C003 kept mixed-case email, and C005 got the wrong country. On the fact side, A104 had the wrong balance and A105 pointed to no customer. I automated those checks and locked them with 22 PyTest cases."

### Level 1 — Fundamentals

**Q1. What is ETL?**  
Short: Extract, transform, load.  
Senior: I name the source, the rule, and the target grain, then I test each hop.

**Q2. What is reconciliation?**  
Short: Prove source and target agree.  
Senior: I compare distinct keys, then values on matched keys, then amounts.

**Q3. What is a business key?**  
Short: The id the business uses, such as `customer_id`.  
Senior: I join on the business key. I never reconcile by row number.

**Q4. Full load versus incremental load?**  
Short: Full replaces the set. Incremental applies changes since the last watermark.  
Senior: Full load must match the full source key set. Incremental must apply new and changed keys without dropping untouched keys.

**Q5. SCD Type 1 versus Type 2?**  
Short: Type 1 overwrites. Type 2 keeps history.  
Senior: Type 2 needs one current row, a closed prior row, and no overlapping current flags.

### Questions and answers

**Q6. Why can a job succeed and still be wrong?**  
A. The loader can finish and still write the wrong keys. Validation is a separate control.

**Q7. What do you test first on a new table?**  
A. Grain, keys, counts, nulls, and duplicates. Then mapping rules.

**Q8. What is a control total?**  
A. A count or amount that must tie, such as source customer count versus current target count, plus the key list.

---

## Session 2 — SQL, Python, and framework questions

**Q1. Write SQL for missing customers.**

```sql
SELECT s.customer_id
FROM source_customer s
LEFT JOIN dim_customer t
  ON t.customer_id = s.customer_id AND t.is_current = 'Y'
WHERE t.customer_id IS NULL;
```

**Q2. Write SQL for duplicate current keys.**

```sql
SELECT customer_id, COUNT(*) AS cnt
FROM dim_customer
WHERE is_current = 'Y'
GROUP BY customer_id
HAVING COUNT(*) > 1;
```

**Q3. How do you do the same check in Pandas?**  
A. Outer merge on `customer_id` with `indicator=True`. `left_only` is missing in target.

**Q4. How do you do it in PySpark?**  
A. `source.join(current, on="customer_id", how="left_anti")`.

**Q5. Why did the Pandas merge show C001 twice?**  
A. The target had two current C001 rows. The join multiplied the match.

**Q6. What does your framework read from YAML?**  
A. Environment, paths, and rule values such as default status ACTIVE.

**Q7. What does PyTest add?**  
A. A repeatable gate. The 22 tests fail if the known breaks stop being detected.

**Q8. How do you handle a large table?**  
A. Push the check to SQL or PySpark. Collect only failed keys.

**Q9. How do you test a lookup?**  
A. Join source to lookup, then compare the looked-up name with the target. C005 is the example.

**Q10. How do you test a default?**  
A. Find blank source status and require target ACTIVE. C002 is the example.

Follow-up they often ask: "Counts match. Are you done?"  
Answer: "No. I still compare the key sets. In the lab both sides had 6 keys and the keys were different."

---

## Session 3 — AI, CI, and troubleshooting

**Q1. How do you use an LLM in ETL testing?**  
A. I retrieve the mapping section, ask for JSON test cases, review them, and execute with code.

**Q2. What is RAG?**  
A. Retrieve the mapping chunk, then generate from that chunk.

**Q3. What is an agent in your framework?**  
A. A step with a job: draft cases, draft data, run checks, or write a defect.

**Q4. What do you do if the model invents a column?**  
A. Reject the draft. The schema check fails. The official suite stays unchanged.

**Q5. What does CI run?**  
A. Install, PyTest, and the live examples. A failed known break blocks merge.

**Q6. Production incident: source 10 million, target 9.8 million.**  
Symptom: count gap.  
Investigation: distinct keys, reject table, filter rules, late file.  
SQL: source minus target keys, and reject counts.  
Root cause: often a reject, a failed lookup, or a partial load.  
Fix and retest: reload or repair, then rerun key and amount checks.

**Q7. Duplicate current rows appeared.**  
A. Check the SCD2 merge. Two current flags for one customer_id. In the lab that key is C001.

**Q8. One column suddenly became NULL.**  
A. Check the latest mapping, the default rule, and the source file. C002 shows a default that was not applied.

**Q9. Fact amount does not match.**  
A. Compare grain and balance. A104 source 75.25, target 70.25.

**Q10. CDC delete did not apply.**  
A. The deleted key is still current. Check the CDC apply job and the current flag.

---

## Session 4 — Senior, behavioral, and mock round

### STAR examples

Use your own facts. The shape:

**Difficult defect.** Situation: counts matched. Task: prove completeness. Action: key-level minus found a missing id and an extra id. Result: the load was held and the key check became mandatory.

**Automation.** Situation: nightly Excel compare. Task: repeatable evidence. Action: Python checks plus PyTest. Result: the same breaks are caught every run.

**Conflict with a developer.** Situation: developer said the job was green. Task: show the data risk. Action: sent failed keys, not a vague complaint. Result: fix and retest on those keys.

### Mock interview

Answer out loud before you read the model line.

1. Tell me about yourself.  
Model: role, ETL focus, automation tools, one defect story.

2. Explain source-to-target validation.  
Model: keys, then values, then amounts, then rejects.

3. Counts match. What next?  
Model: distinct keys and the minus queries.

4. How do you test SCD2?  
Model: one current row, closed history, tracked attribute, end dates.

5. Pandas or PySpark?  
Model: Pandas for small files, PySpark or SQL for large tables, same rule.

6. How does PyTest fit?  
Model: each rule is a test with failed keys.

7. How do you use RAG?  
Model: retrieve mapping, then draft the case.

8. Who decides pass or fail when AI is in the framework?  
Model: the deterministic check.

9. A fact row has no customer. What is the check?  
Model: referential integrity. Lab example A105.

10. Why should we hire you?  
Model: I can find the break, automate it, and explain it in business keys.

Score yourself 1 to 10 on clarity, evidence, and whether you named a key.

### Leadership angle

A lead adds scope, risk, and the gate. Which tables are in the release? Which checks are mandatory? Who owns a failed key? What is the exit criterion? The exit criterion is: mandatory checks pass, open breaks are explained, and the suite is green in CI.

### Cheat sheet

- Grain and business key first
- Count, distinct count, key minus
- Missing key versus value break
- Lookup, default, transform, SCD2, fact, CDC
- Pandas outer merge, Spark left anti
- PyTest plus CI
- RAG grounds the draft
- Code decides pass or fail
- Evidence: key, expected, actual, batch date

### 30-day study order

P0: Modules 1, 2, 6, and 10.  
P1: Modules 3, 4, and 9.  
P2: Modules 5 and 7.  
P3: CV polish in Module 8.
