# Module 4 — PySpark for Automation

6 sessions. Goal: run the same ETL checks on data that is too large for one machine's memory.

Live file: `labs/pyspark_labs.py`

```bash
cd training-guides/ai-powered-etl-automation-testing/labs
python3 -c "from pyspark_labs import duplicate_current_customers, missing_customers, stop_spark; print(duplicate_current_customers()); print(missing_customers()); stop_spark()"
```

Expected:

```text
['C001']
['C004']
```

Java is required. This lab uses `local[1]`.

---

## Session 1 — Spark session and DataFrame

**Layman story.** Pandas is one clerk with one ledger. Spark is a team of clerks. You still ask the same question: which customer ids are missing? Spark splits the work.

**Live example.**

```python
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder.master("local[1]")
    .appName("etl-training-lab")
    .getOrCreate()
)
target = spark.read.option("header", True).csv("data/target_dim_customer.csv")
target.show(5)
```

### Questions and answers

**Q1. What is PySpark?**  
A. The Python API for Apache Spark. It runs DataFrame work across partitions.

**Q2. What is a SparkSession?**  
A. The entry point. It creates DataFrames and runs SQL.

**Q3. What does `local[1]` mean?**  
A. Run Spark on this machine with one worker thread. Good for a lab. A cluster uses a master URL.

**Q4. How do you read a CSV in Spark?**  
A. `spark.read.option("header", True).csv(path)`.

**Q5. Why set a log level in a test lab?**  
A. Spark is noisy. ERROR keeps the test output readable.

---

## Session 2 — Select, filter, and withColumn

**Layman story.** Filter is the sieve. Select is the columns you keep. withColumn is a new stamp on every row, such as a lowercased email.

```python
from pyspark.sql import functions as F

current = target.filter(F.col("is_current") == "Y")
emails = current.select("customer_id", F.lower(F.trim(F.col("email"))).alias("email_std"))
```

### Questions and answers

**Q1. How do you keep current dimension rows?**  
A. `filter(F.col("is_current") == "Y")`.

**Q2. How do you standardize email in Spark?**  
A. `F.lower(F.trim(F.col("email")))`.

**Q3. Why alias a new column?**  
A. You can compare the standardized value with the stored target value.

**Q4. What is lazy evaluation?**  
A. Spark builds a plan and runs it when you ask for a result, such as `show`, `count`, or `collect`.

**Q5. Why avoid `collect()` on a huge frame?**  
A. `collect` brings every row to the driver. Collect only the small break set.

---

## Session 3 — Aggregations and duplicates

**Layman story.** Group by customer id and count. A count above 1 is a duplicate current row.

```python
dupes = (
    target.filter(F.col("is_current") == "Y")
    .groupBy("customer_id")
    .count()
    .filter(F.col("count") > 1)
)
```

Live result: C001.

### Questions and answers

**Q1. How do you find duplicate keys in Spark?**  
A. Group by the key, count, and keep count greater than 1.

**Q2. Why filter current rows first for an SCD2 table?**  
A. History rows reuse the business key on purpose. The uniqueness rule applies to current rows.

**Q3. How do you get a control total by country?**  
A. `groupBy("country_name").agg(F.count("*"), F.sum("credit_limit"))`.

**Q4. What is a shuffle?**  
A. Spark moves rows with the same key to the same worker so a group or join can finish.

**Q5. Why can a duplicate key break a later join?**  
A. The join multiplies rows. Amount totals then look larger than the source.

---

## Session 4 — Joins and missing keys

**Layman story.** A left anti join is a roll call that returns only the people who did not answer.

```python
missing = source.join(current, on="customer_id", how="left_anti")
```

Live result: C004.

### Questions and answers

**Q1. What does `left_anti` return?**  
A. Source rows with no match on the target.

**Q2. What does `left_semi` return?**  
A. Source rows that do have a match, without adding target columns.

**Q3. When do you use an inner join in testing?**  
A. When you compare values on keys that exist on both sides.

**Q4. When do you use a full outer join?**  
A. When you need missing keys and extra keys in one result.

**Q5. How do you test a lookup in Spark?**  
A. Join source to the lookup, then join to target, then filter where names differ. C005 is the lab break.

**Q6. What is a broadcast join?**  
A. Spark sends a small table, such as `country_lookup`, to every worker. Use it for small lookups.

---

## Session 5 — SQL on Spark and data quality rules

**Layman story.** Many testers already think in SQL. Spark can run that SQL on the same files.

```python
target.createOrReplaceTempView("dim_customer")
spark.sql("""
SELECT customer_id, COUNT(*) AS current_count
FROM dim_customer
WHERE is_current = 'Y'
GROUP BY customer_id
HAVING COUNT(*) > 1
""").show()
```

### Questions and answers

**Q1. Why register a temp view?**  
A. So you can write the check in SQL and still run it on Spark.

**Q2. Write a null check in Spark SQL.**  
A. `SELECT customer_id FROM dim_customer WHERE is_current = 'Y' AND trim(status) = ''`.

**Q3. How do you compare source and target counts in SQL?**  
A. Two count queries, then a key-level minus query. Counts alone can match while keys differ.

**Q4. How do you test referential integrity?**  
A. Left join fact to current dim on `customer_sk` and keep fact rows with a null dim key. A105 fails.

**Q5. Where should a heavy check run?**  
A. Close to the data. If the table is already in Databricks or a warehouse, SQL on that engine is often better than pulling everything to the driver.

---

## Session 6 — PySpark in the automation framework

**Layman story.** The framework should not care whether the table came from CSV or a lake. A reader returns a table. A check returns failed keys. A reporter writes the break.

### Questions and answers

**Q1. How does PySpark fit with Pandas?**  
A. Pandas for small files and quick profiles. PySpark for large lake tables. The rule stays the same.

**Q2. How do you fail a PyTest test from a Spark check?**  
A. Collect the small failed-key list and assert it is empty.

**Q3. What should you stop at the end of a lab?**  
A. The Spark session, with `spark.stop()`.

**Q4. What is a partition in testing terms?**  
A. A slice of the data. A filter on `as_of_date` or `load_ts` keeps the check on the batch you mean to test.

**Q5. Name three Spark checks you would automate first.**  
A. Distinct key count versus row count, source minus target keys, and mandatory-column blanks.

**Q6. What warning can appear with Pandas 3?**  
A. PySpark may warn that Pandas 3 is not fully supported. This lab's CSV checks do not depend on converting Spark frames to Pandas.

**Q7. How do you prove the Spark result matches the Pandas result?**  
A. Both must return duplicate key C001 and missing key C004 on the defective target.

**Q8. What do you log for a Spark failure?**  
A. Check name, source path, target path, failed key count, and a sample of keys.

---

## Practice

1. Run the live Spark commands and confirm C001 and C004.
2. Write the left anti join yourself.
3. Explain why history rows must be excluded from the current-key duplicate check.
