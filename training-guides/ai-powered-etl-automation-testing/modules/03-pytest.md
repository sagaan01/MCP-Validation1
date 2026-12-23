# Module 3 — PyTest for Automation

1 session. Goal: turn each ETL rule into a test that fails with evidence.

Live file: `tests/test_online_22.py`

```bash
cd training-guides/ai-powered-etl-automation-testing
python3 -m pytest tests/test_online_22.py -q
```

Expected: `22 passed`.

---

## What PyTest is doing

**Layman story.** A checklist on paper can be skipped. A PyTest test is a checklist the computer runs. If C004 is missing, the test fails and CI stops the load.

**Technical meaning.** PyTest discovers functions named `test_*`. An `assert` that is false fails the test. A fixture prepares data once and shares it.

**Live example.**

```python
def test_02_blank_status_defaults_to_active():
    assert default_status("") == "ACTIVE"
```

```python
def test_07_duplicate_current_customer():
    assert _by_name(run_all_checks(), "duplicate_record")["failed_keys"] == ["C001"]
```

### Questions and answers

**Q1. What is PyTest?**  
A. A Python test runner. It finds tests, runs them, and reports pass or fail.

**Q2. How does PyTest find a test?**  
A. File names `test_*.py` or `*_test.py`, and functions named `test_*`.

**Q3. What does `assert` do?**  
A. If the condition is false, the test fails and PyTest shows the compared values.

**Q4. What is a fixture?**  
A. A setup function marked with `@pytest.fixture`. Use it for a Spark session, a loaded DataFrame, or a temp folder.

**Q5. Why is `conftest.py` useful?**  
A. It shares fixtures and path setup. This lab uses it to put `labs/` on `sys.path`.

**Q6. What is parametrize?**  
A. One test body, many inputs. Example: several bad emails, each expected to fail.

```python
import pytest

@pytest.mark.parametrize("email", ["bad-email", "a@", "no-domain.com"])
def test_bad_email(email):
    assert "@" not in email or "." not in email.split("@")[-1]
```

**Q7. How should an ETL test assert?**  
A. Assert the status and the failed keys. A bare `assert False` does not tell the developer which customer broke.

**Q8. What is the difference between a unit test and a reconciliation test?**  
A. A unit test checks one function, such as `default_status`. A reconciliation test loads source and target and checks the business rule.

**Q9. Why keep tests independent?**  
A. Test 12 must not depend on test 11 having cleaned the file. Each test reads the known sample data.

**Q10. How do you run one test?**  
A. `python3 -m pytest tests/test_online_22.py::test_07_duplicate_current_customer -q`

**Q11. What should CI do with a failed PyTest run?**  
A. Fail the pipeline, keep the log, and block promotion.

**Q12. Why test the check itself?**  
A. A broken check can pass a bad load or fail a good load. The clean target file is the proof that a correct dimension passes.

**Q13. What is a good failure message for C004?**  
A. `missing in target: C004`. The key is the message.

**Q14. How do you skip a test that needs a warehouse password in local study?**  
A. Mark it `@pytest.mark.skip` or skip when the environment variable is absent. Do not hard-code the password.

**Q15. Where do the 22 online tests live?**  
A. `tests/test_online_22.py`. Module 10 explains each one.

---

## Mini framework layout

```text
labs/           rules and readers
tests/          pytest files
labs/config/    environment YAML
labs/data/      source, lookup, target
```

Spoken close: "I write the rule as a function, then I lock it with PyTest. The test names the key, CI runs the same test, and a red test stops the load."
