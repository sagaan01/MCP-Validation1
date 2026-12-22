# BIP Data Quality validation handbook

Teaching handbook for the BIP US Data Quality Automation Engineer role. It starts with basic Python and SQL and ends with the validations used to reconcile trades to risk positions.

## Study

1. Read `BIP-Data-Quality-Validation-Handbook.md`.
2. Run the lab.
3. Explain the `11000.00` break without looking at the notes.

## Lab

```bash
cd interview-prep/bip-dq-validation-handbook/lab
python3 -m pytest -q
python3 dq_lab.py
```

## Files

| File | Use |
| --- | --- |
| `BIP-Data-Quality-Validation-Handbook.md` | Basics through advanced validations, with the trade example |
| `lab/` | CSV extracts, Python checks, SQL checks, and pytest |
| `BIP-Data-Quality-Validation-Handbook.docx` | Downloadable Word copy |
| `build_docx.py` | Rebuilds the Word copy |
