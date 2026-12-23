# Module 1 — Python for Automation and AI

10 sessions. Goal: write small Python that a tester can trust on a customer file.

Live file: `labs/python_labs.py`  
Run:

```bash
cd training-guides/ai-powered-etl-automation-testing/labs
python3 -c "from python_labs import *; print(normalize_email(' Ada.Lovelace@Example.com ')); print(default_status('')); print(classify_credit_limit('1000.50')); print(load_customer_ids())"
```

Expected:

```text
ada.lovelace@example.com
ACTIVE
HIGH
['C001', 'C002', 'C003', 'C004', 'C005', 'C006']
```

---

## Session 1 — Setup and the first program

**Layman story.** Before you test a night load, you need a workbench. Python is the workbench. PyCharm or a terminal is the desk. A `.py` file is the checklist you can run again tomorrow.

**Technical meaning.** Install Python 3.12. Confirm with `python3 --version`. A program is a text file of instructions. Indentation is part of the syntax.

**Live example.**

```python
print("ETL lab ready")
```

### Questions and answers

**Q1. Why do ETL testers use Python?**  
A. Python can read files, apply mapping rules, compare source and target, write break reports, and run inside CI. The same check runs every night.

**Q2. How do you prove Python is installed?**  
A. Run `python3 --version` and `python3 -c "print('ok')"`. Both must succeed in the same environment the job will use.

**Q3. What is the difference between the Python console and a `.py` file?**  
A. The console runs one line and forgets it. A `.py` file is saved, reviewed, and rerun in CI.

**Q4. What does `print` do in a validation job?**  
A. It shows evidence. In a framework, prefer logging for the official record, and keep `print` for a quick lab.

**Q5. What is a virtual environment?**  
A. A private folder of packages for this project. It stops one project's Pandas version from breaking another project.

---

## Session 2 — Variables, strings, and types

**Layman story.** A customer id is a label on a folder. A credit limit is money. If you treat money like a loose decimal, 0.1 + 0.2 can become 0.30000000000000004. Keep ids as text and money as `Decimal`.

**Live example.** `normalize_email(" Ada.Lovelace@Example.com ")` returns `ada.lovelace@example.com`.

```python
from decimal import Decimal

customer_id = "C001"          # identifier stays text
credit_limit = Decimal("1000.50")
email = " Ada.Lovelace@Example.com ".strip().lower()
```

### Questions and answers

**Q1. Why keep `customer_id` as a string?**  
A. Ids can have leading zeros or letters. If Python or Pandas turns `0012` into `12`, the join fails.

**Q2. Why use `Decimal` for credit_limit?**  
A. `Decimal("1000.50")` keeps the exact amount. A binary float can create a false mismatch.

**Q3. What does `strip().lower()` do to an email?**  
A. It removes surrounding spaces and stores one standard case, which is the mapping rule in this lab.

**Q4. What is type casting?**  
A. Changing a value from one type to another, such as `Decimal("2500.00")` from the text read out of a CSV.

**Q5. Is Python case-sensitive?**  
A. Yes. `Status` and `status` are different names. Column names in a file must match exactly.

**Q6. What is the difference between `=` and `==`?**  
A. `=` stores a value. `==` compares two values and returns True or False.

---

## Session 3 — Conditions

**Layman story.** A gate asks: is status blank? If yes, write ACTIVE. If the customer is INACTIVE, credit limit must be 0. Conditions are those gates.

**Live example.** `default_status("")` returns `ACTIVE`. `classify_credit_limit("1000.50")` returns `HIGH`.

```python
def default_status(status: str) -> str:
    return status.strip() or "ACTIVE"
```

### Questions and answers

**Q1. When do you use `if / elif / else` in ETL testing?**  
A. When a rule has branches: blank status, invalid email, negative amount, unknown country code.

**Q2. What does `and` require?**  
A. Both conditions must be true. Example: status is ACTIVE and credit_limit is greater than 0.

**Q3. What does `or` require?**  
A. At least one condition is true. Example: email is blank or email has no `@`.

**Q4. Why is a blank string treated as missing in this lab?**  
A. CSV files often store a missing status as empty text, not as a database NULL. The check must treat both as missing.

**Q5. What is a truthy value?**  
A. A value Python treats as true in a condition. A non-empty string is true. An empty string is false. That is why `status.strip() or "ACTIVE"` works.

---

## Session 4 — Loops

**Layman story.** A file has 6 customers today and 6 million tomorrow. You do not write 6 million checks. You write one check and walk every row.

**Live example.** `load_customer_ids()` walks the source file and returns every `customer_id`.

```python
ids = []
with open("data/source_customer.csv", encoding="utf-8") as handle:
    next(handle)  # skip header
    for line in handle:
        ids.append(line.split(",", 1)[0])
```

### Questions and answers

**Q1. When do you use a `for` loop?**  
A. When you know the collection: each row, each column, each mapping rule.

**Q2. When do you use a `while` loop?**  
A. When you repeat until a condition changes, such as retrying a file that has not arrived yet.

**Q3. What does `continue` do?**  
A. It skips the rest of the current row and moves to the next row. Use it for a header or a comment line.

**Q4. What does `break` do?**  
A. It stops the loop. Use it when a control file says the batch is aborted.

**Q5. Why is a loop important in ETL automation?**  
A. The rule must run for every record. A loop is how one rule becomes a full-file validation.

**Q6. What is a common loop bug in reconciliation?**  
A. Comparing by row number instead of business key. Row 4 in source is not always row 4 in target.

---

## Session 5 — List, tuple, and dictionary

**Layman story.** A list is a tray of break rows. A tuple is a sealed label, such as `(as_of_date, customer_id)`. A dictionary is the config card: column name in, rule out.

**Live example.**

```python
failed_keys = ["C004", "C007"]
grain = ("2026-12-21", "C001")
rule = {"column": "status", "default": "ACTIVE"}
```

### Questions and answers

**Q1. Why is a list the usual home for failed keys?**  
A. Order is kept, duplicates can be seen, and the list can be written to a report.

**Q2. Why use a tuple for a composite key?**  
A. A tuple can be a dictionary key or a set member. A list cannot.

**Q3. Why is a dictionary the backbone of a config-driven framework?**  
A. The YAML or JSON config becomes a dictionary. The runner reads `rules["default_status"]` instead of hard-coding ACTIVE in ten files.

**Q4. How do you find keys in source and not in target?**  
A. `set(source_ids) - set(target_ids)`. In this lab that difference is `{C004}`.

**Q5. What happens if you use a list as a dictionary key?**  
A. Python raises `TypeError`. Use a tuple.

**Q6. How do you count duplicates with a dictionary?**  
A. Walk the keys and add 1 each time. Any key with a count above 1 is a duplicate. In the defective target, C001 has count 2.

---

## Session 6 — Functions

**Layman story.** A function is a named stamp. You stamp "normalize email" on every row the same way. If the rule changes, you change the stamp once.

**Live example.** `normalize_email`, `default_status`, and `classify_credit_limit` in `labs/python_labs.py`.

### Questions and answers

**Q1. What is a function?**  
A. A reusable block with a name, optional inputs, and an optional return value.

**Q2. Why should a validation return a result instead of only printing?**  
A. PyTest, the report writer, and the defect agent all need a value they can assert on.

**Q3. What is a default argument?**  
A. A value used when the caller omits it. Example: `source_system="CRM"`.

**Q4. What is the difference between a required argument and a keyword argument?**  
A. A required argument must be passed. A keyword argument is passed by name, such as `default_status(status="")`.

**Q5. Why return both status and failed keys?**  
A. PASS or FAIL tells the pipeline what to do. Failed keys tell the developer what to fix.

**Q6. Write a function that flags a negative credit limit.**

```python
from decimal import Decimal

def is_negative_limit(value: str) -> bool:
    return Decimal(value) < 0
```

---

## Session 7 — File handling

**Layman story.** The night batch leaves a CSV on disk. Your job opens it, reads it, and writes a break file. If you forget to close the file, the next job can fail on a lock or a partial write.

**Live example.** `load_customer_ids()` opens `source_customer.csv` with `with`, skips the header, and returns the ids.

### Questions and answers

**Q1. Why use `with open(...)`?**  
A. The file closes even if a row raises an error.

**Q2. What do modes `r`, `w`, and `a` mean?**  
A. `r` reads. `w` writes and replaces. `a` appends.

**Q3. Why read a CSV with `dtype=str` in Pandas later?**  
A. It keeps ids, dates, and amounts as text until you choose the type. That protects leading zeros and exact decimals.

**Q4. When do you use Parquet instead of CSV?**  
A. When the lake stores typed columnar files. Parquet keeps types and is faster for large scans.

**Q5. How does Python talk to a database?**  
A. A connector runs SQL and returns rows. The tester still compares those rows to the source by business key.

**Q6. What should a validation do if the source file is missing?**  
A. Fail clearly, log the path, and stop. A missing file is not a pass.

---

## Session 8 — Exception handling

**Layman story.** A bad amount is a pothole. If the program crashes with no message, the night operator cannot see which row broke. If the program swallows the error, a bad load looks green.

**Live example.**

```python
from decimal import Decimal

def parse_amount(value: str) -> Decimal:
    try:
        return Decimal(value)
    except Exception as exc:
        raise ValueError(f"credit_limit is not numeric: {value}") from exc
```

### Questions and answers

**Q1. What is an exception?**  
A. An error raised while the program runs, such as a missing file or a bad number.

**Q2. Why catch a specific exception?**  
A. `ValueError` for a bad amount is different from `FileNotFoundError`. The operator needs the right message.

**Q3. Why avoid a bare `except:`?**  
A. It can hide a real bug, including a keyboard interrupt or a programming error.

**Q4. What do `else` and `finally` do?**  
A. `else` runs when no exception happened. `finally` always runs, and is used for cleanup.

**Q5. Name five common exceptions.**  
A. `ValueError`, `TypeError`, `KeyError`, `IndexError`, `FileNotFoundError`.

**Q6. Should a failed row stop the whole file?**  
A. For a control total or a missing file, yes. For row-level data quality, collect the breaks, then fail at the end with the full list.

---

## Session 9 — Classes, objects, and modules

**Layman story.** A class is a blank customer card. An object is one filled card for C002. A module is a drawer of related cards and stamps, such as `python_labs.py`.

**Live example.**

```python
from python_labs import CustomerRule

rule = CustomerRule("C002", "")
print(rule.is_active())  # True, because blank status becomes ACTIVE
```

### Questions and answers

**Q1. What is a class?**  
A. A blueprint for data and behavior. `CustomerRule` stores a customer id and status and can answer `is_active()`.

**Q2. What is `__init__`?**  
A. The constructor. It runs when the object is created and sets the starting values.

**Q3. What is the difference between an instance variable and a class variable?**  
A. An instance variable belongs to one object, such as `self.customer_id`. A class variable is shared by every object of that class.

**Q4. What is a module?**  
A. A `.py` file you can import. `python_labs.py` is a module.

**Q5. What is the difference between `import python_labs` and `from python_labs import default_status`?**  
A. The first keeps the module name. The second brings one function into the current namespace.

**Q6. Why put validation helpers in a module?**  
A. Tests, the framework runner, and the live demo can all import the same rule.

---

## Session 10 — Inheritance and packages

**Layman story.** A child card can reuse the parent card and add one extra field. `AuditedCustomerRule` reuses status defaulting and adds `source_system`.

**Live example.**

```python
from python_labs import AuditedCustomerRule

rule = AuditedCustomerRule("C002", "")
print(rule.is_active(), rule.source_system)  # True CRM
```

### Questions and answers

**Q1. What is inheritance?**  
A. A child class reuses a parent class. `AuditedCustomerRule` inherits `CustomerRule`.

**Q2. What does `super().__init__` do?**  
A. It runs the parent constructor so the child does not rewrite the shared setup.

**Q3. What is single inheritance?**  
A. One parent, one child.

**Q4. What is multilevel inheritance?**  
A. A chain: parent, child, grandchild.

**Q5. What is multiple inheritance?**  
A. One child with more than one parent. Use it sparingly. Prefer composition when the relationship is "has a" rather than "is a".

**Q6. What is a package?**  
A. A folder of modules, often with `__init__.py`. A framework package can hold readers, checks, and reporters.

**Q7. Why does this matter for an ETL framework?**  
A. A base check class can own logging and result shape. Each rule class only owns the comparison.

---

## Session drill

1. Read C002 from the source file and show that status is blank.
2. Call `default_status` and show ACTIVE.
3. Explain why the defective target fails the default-value check for C002.
4. Write the failed key to a list and print it.

Spoken close: "I keep identifiers as text, money as Decimal, and each mapping rule in a function. Then I can test the function, reuse it in the framework, and show the failed key when the target is wrong."
