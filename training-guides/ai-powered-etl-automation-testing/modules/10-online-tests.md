# Module 10 — Online Test, 22 tests

These 22 tests match `tests/test_online_22.py`.

How to sit the test:

1. Read the question.
2. Write your answer.
3. Run the matching PyTest case.
4. Then read the model answer.

```bash
cd training-guides/ai-powered-etl-automation-testing
python3 -m pytest tests/test_online_22.py -q
```

Expected: `22 passed`.

---

## Test 1 — Email standardization

**Question.** What does `normalize_email(" Ada.Lovelace@Example.com ")` return?  
**Answer.** `ada.lovelace@example.com`  
**Live example.** Trim spaces, then lowercase. This is the transformation rule for email.

## Test 2 — Default status

**Question.** Source status is blank. What should the target status be?  
**Answer.** `ACTIVE`  
**Live example.** `default_status("")` returns `ACTIVE`. Defective target C002 fails this rule.

## Test 3 — Credit band

**Question.** What band does `classify_credit_limit("1000.50")` return?  
**Answer.** `HIGH`  
**Live example.** Amounts of 1000 and above are HIGH in the lab function.

## Test 4 — Inheritance

**Question.** `AuditedCustomerRule("C002", "")` — is the customer active, and what is the source system?  
**Answer.** Active is True. Source system is CRM.  
**Live example.** The child class reuses default status and adds `source_system`.

## Test 5 — Pandas key breaks

**Question.** Which customer is missing in target, and which is unexpected?  
**Answer.** Missing C004. Unexpected C007.  
**Live example.** `reconcile_customers()` uses an outer merge.

## Test 6 — Equal counts

**Question.** Source has 6 distinct customers and the defective current target has 6 distinct customer ids. Does record count pass?  
**Answer.** No. The key sets differ.  
**Live example.** `record_count` fails with missing C004 and extra C007.

## Test 7 — Duplicate

**Question.** Which current customer id is duplicated?  
**Answer.** C001  
**Live example.** Two current rows share customer_id C001.

## Test 8 — Default break

**Question.** Which customer fails the default-value check?  
**Answer.** C002  
**Live example.** Source status is blank. Target status is still blank.

## Test 9 — Lookup break

**Question.** Which customer fails the country lookup?  
**Answer.** C005  
**Live example.** Source country is IN, expected India, target says United States.

## Test 10 — Transformation break

**Question.** Which customer fails the email transformation?  
**Answer.** C003  
**Live example.** Target email is still `Grace.Hopper@Example.com`.

## Test 11 — Clean target

**Question.** On the clean dimension, what is the status of record count, duplicate, lookup, default, and transformation?  
**Answer.** All PASS.  
**Live example.** `run_all_checks(use_clean_target=True)`.

## Test 12 — Fact balance

**Question.** Which fact accounts fail the fact-table check?  
**Answer.** A104 and A105.  
**Live example.** A104 balance is 70.25 and source is 75.25. A105 is extra.

## Test 13 — Referential integrity

**Question.** Which fact account has no current customer?  
**Answer.** A105  
**Live example.** customer_sk 9999 is not on the current dimension.

## Test 14 — PySpark

**Question.** What do the Spark duplicate and missing-key checks return?  
**Answer.** Duplicate `['C001']`. Missing `['C004']`.  
**Live example.** Same breaks as Pandas, on a Spark DataFrame.

## Test 15 — RAG retrieval

**Question.** Which mapping section should retrieval return for "blank status default"?  
**Answer.** Default is retrieved. The lab may also return Mandatory, because that section also talks about status.  
**Live example.** `retrieve("blank status default")` returns Default first.

## Test 16 — Test-case agent

**Question.** What check does the test-case agent return for "What should happen when status is blank?"  
**Answer.** `default_value`  
**Live example.** The case also includes steps and the expected ACTIVE result.

## Test 17 — Chatbot route

**Question.** Where does "Please generate test data for lookup failures" route?  
**Answer.** `test_data_agent`  
**Live example.** The router checks "test data" before the broader generate phrase.

## Test 18 — Defect agent

**Question.** What does the defect agent do with the failed record-count result?  
**Answer.** It creates a defect whose failed keys include C004.  
**Live example.** Evidence comes from the check result, not from a guess.

## Test 19 — No defect on pass

**Question.** Does a passing clean record-count check create a defect?  
**Answer.** No.  
**Live example.** `create_defect` returns nothing when status is PASS.

## Test 20 — Incremental load

**Question.** Previous keys are C001 to C005. Does the incremental check pass on the defective target?  
**Answer.** Yes. The new key C006 is present.  
**Live example.** Incremental load can pass while full-load key reconcile still fails.

## Test 21 — Truncate and load

**Question.** Which stale key fails the truncate-and-load check?  
**Answer.** C007  
**Live example.** A truncate load should not leave a key that is absent from source.

## Test 22 — SCD Type 2 history

**Question.** Does the history sample pass the SCD2 check?  
**Answer.** Yes.  
**Live example.** C001 has a closed prior row and one current row. C002 has one current row with end date 9999-12-31.

---

## Score sheet

| Score | Meaning |
| --- | --- |
| 20–22 | Ready to explain the lab in an interview |
| 16–19 | Rerun the failed module and the live example |
| Below 16 | Restudy Modules 1, 2, and 6 before the mock interview |

After the test, explain Test 6 out loud in four sentences: the counts, the missing key, the extra key, and the check you would automate.
