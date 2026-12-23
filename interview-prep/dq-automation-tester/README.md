# Data Quality Automation Tester — revision pack

Rapid-revision handbook for a Python and SQL data-quality automation interview, plus a runnable ShopLane orders and payments mini project.

## Study

1. Read `01-rapid-revision-handbook.md`.
2. Run the mini project.
3. Use the cheat sheet at the end of the handbook before the interview.

## Run the mini project

```bash
cd interview-prep/dq-automation-tester/mini_project
python3 -m pip install pytest pandas pyarrow
python3 -m pytest -q
python3 -m dq.run
python3 -m dq.run --data data/dirty
```

The clean batch should pass. The dirty batch should fail and print rule ids.

## Files

| File | Use |
| --- | --- |
| `01-rapid-revision-handbook.md` | Concepts, project walkthrough, Q&A, cheat sheet |
| `mini_project/` | SQL, Python, fixtures, and pytest checks |
| `DQ-Automation-Tester-Revision-Handbook.docx` | Downloadable Word copy of the handbook |
