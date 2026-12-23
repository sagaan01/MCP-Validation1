# Module 2 — Pandas for Automation and AI

2 sessions. Goal: compare source and target as tables, not as row numbers.

Live file: `labs/pandas_labs.py`

```bash
cd training-guides/ai-powered-etl-automation-testing/labs
python3 -c "from pandas_labs import reconcile_customers, country_summary; print(reconcile_customers().to_string(index=False)); print(country_summary().to_string(index=False))"
```

Expected reconciliation:

```text
customer_id           break_type
       C001          matched_key
       C001          matched_key
       C002          matched_key
       C003          matched_key
       C004    missing_in_target
       C005          matched_key
       C006          matched_key
       C007 unexpected_in_target
```

C001 appears twice because the defective target has two current rows. That is a merge explosion. Always check key uniqueness before you trust a join.

---

## Session 1 — Read, filter, and profile a file

**Layman story.** Excel shows you the sheet. Pandas gives the same sheet to a program, so the same profile runs every night: row count, blank status, duplicate ids, amount total.

**Live example.**

```python
import pandas as pd

source = pd.read_csv("data/source_customer.csv", dtype=str, keep_default_na=False)
print(len(source))
print(source.loc[source["status"] == "", "customer_id"].tolist())
```

Expected: 6 rows, and blank status on `C002`.

### Questions and answers

**Q1. What is a DataFrame?**  
A. A table with named columns. Each ETL file or query result can become a DataFrame.

**Q2. Why pass `dtype=str` and `keep_default_na=False`?**  
A. Ids stay text. A blank status stays `""` instead of becoming a float NaN that later comparisons mishandle.

**Q3. How do you count rows and distinct keys?**  
A. `len(df)` and `df["customer_id"].nunique()`. If those two numbers differ, the key is not unique.

**Q4. How do you find null or blank mandatory fields?**  
A. `df[df["status"].str.strip() == ""]`. In the defective target this returns C002.

**Q5. How do you find duplicate current customers?**  
A. Filter `is_current == "Y"`, then `value_counts()` on `customer_id`. C001 has count 2.

**Q6. Why profile before you reconcile?**  
A. A dirty key, a blank, or a duplicate will distort the join. Profile first, then compare.

**Q7. What is the grain of `source_customer.csv`?**  
A. One row per `customer_id`.

**Q8. How do you convert credit_limit for a total?**  
A. Convert after the key checks: `df["credit_limit"].map(Decimal)` or a numeric type if the report is not a penny tie-out.

---

## Session 2 — Merge, groupby, and reconciliation

**Layman story.** Reconciliation is a roll call. Call each source id. If the target does not answer, the customer is missing. If the target answers twice, the customer is duplicated. If a stranger answers, the target has an extra row.

**Live example.** `reconcile_customers()` uses an outer merge and the `_merge` indicator.

```python
merged = source.merge(current, on="customer_id", how="outer", indicator=True)
```

| `_merge` | Meaning in this lab |
| --- | --- |
| both | Key exists on both sides |
| left_only | C004 missing in target |
| right_only | C007 unexpected in target |

Country summary from the source:

| country_code | customer_count | credit_total |
| --- | ---: | ---: |
| IN | 2 | 1000.50 |
| UK | 1 | 1800.00 |
| US | 3 | 4601.00 |

### Questions and answers

**Q1. Why use an outer merge for reconciliation?**  
A. An inner merge keeps only matched keys and hides C004 and C007.

**Q2. What does `indicator=True` add?**  
A. A `_merge` column that says both, left_only, or right_only.

**Q3. Why did C001 appear twice after the merge?**  
A. The target current set has two C001 rows. The merge multiplies the source row. Check duplicates before the value comparison.

**Q4. How do you compare a mapped column after the keys match?**  
A. Merge on `customer_id`, then compare source-derived email with target email. C003 fails because `Grace.Hopper@Example.com` was not lowercased.

**Q5. What does `groupby` do in a control total?**  
A. It rolls amounts to a business slice, such as country. Source US credit total is 4601.00.

**Q6. Count matched. Why is that not enough?**  
A. Source count is 6 and defective current target count is 6. The keys still differ: C004 out, C007 in.

**Q7. How do you check a lookup with Pandas?**  
A. Join source to `country_lookup` on `country_code`, then compare the lookup name with target `country_name`. C005 fails.

**Q8. How do you write a break file?**  
A. Filter the merged frame to the break rows and call `to_csv("breaks.csv", index=False)`.

**Q9. What is a left anti join in Pandas?**  
A. A left merge, then keep rows where the target key is missing. That is the missing-in-target set.

**Q10. When is Pandas the wrong tool?**  
A. When the file no longer fits in memory. Then use PySpark or push the check into SQL on the warehouse.

---

## Practice

1. Prove that equal counts hid a key swap.
2. Show the duplicate C001 rows.
3. Show the C005 lookup break.
4. Write one sentence a developer can act on: "C004 is in source and missing from current dim_customer. C007 is in target and not in source."
