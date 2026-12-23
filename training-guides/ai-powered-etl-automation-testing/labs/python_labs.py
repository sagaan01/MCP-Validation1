"""Small Python examples used by Module 1 live drills."""

from __future__ import annotations

from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "source_customer.csv"


def normalize_email(email: str) -> str:
    return email.strip().lower()


def default_status(status: str) -> str:
    return status.strip() or "ACTIVE"


def classify_credit_limit(value: str) -> str:
    amount = Decimal(value)
    if amount < 0:
        return "INVALID"
    if amount == 0:
        return "ZERO"
    if amount < 1000:
        return "STANDARD"
    return "HIGH"


def load_customer_ids(path: Path = DATA) -> list[str]:
    ids = []
    with path.open(encoding="utf-8") as handle:
        next(handle)
        for line in handle:
            ids.append(line.split(",", 1)[0])
    return ids


class CustomerRule:
    def __init__(self, customer_id: str, status: str):
        self.customer_id = customer_id
        self.status = default_status(status)

    def is_active(self) -> bool:
        return self.status == "ACTIVE"


class AuditedCustomerRule(CustomerRule):
    def __init__(self, customer_id: str, status: str, source_system: str = "CRM"):
        super().__init__(customer_id, status)
        self.source_system = source_system
