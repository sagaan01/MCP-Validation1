"""Local AI-style helpers that run without an API key.

A hosted model can replace generate_test_cases later. The retrieval,
prompt shape, execution gate, and defect record stay the same.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

KNOWLEDGE = Path(__file__).resolve().parent / "knowledge" / "mapping_rules.md"


def load_chunks() -> list[dict]:
    text = KNOWLEDGE.read_text(encoding="utf-8")
    chunks = []
    current_title = "intro"
    current_lines: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current_lines:
                chunks.append({"title": current_title, "text": "\n".join(current_lines).strip()})
            current_title = line[3:].strip()
            current_lines = [line]
        else:
            current_lines.append(line)
    if current_lines:
        chunks.append({"title": current_title, "text": "\n".join(current_lines).strip()})
    return chunks


def retrieve(question: str, limit: int = 2) -> list[dict]:
    words = set(re.findall(r"[a-z0-9]+", question.lower()))
    scored = []
    for chunk in load_chunks():
        chunk_words = set(re.findall(r"[a-z0-9]+", chunk["text"].lower()))
        score = len(words & chunk_words)
        scored.append((score, chunk))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [chunk for score, chunk in scored[:limit] if score > 0]


def build_prompt(question: str) -> str:
    context = "\n\n".join(chunk["text"] for chunk in retrieve(question))
    return (
        "You are an ETL test designer. Use only the mapping rules below.\n"
        "Return JSON with keys: check, steps, expected.\n\n"
        f"Mapping rules:\n{context}\n\n"
        f"Question:\n{question}\n"
    )


def generate_test_cases(question: str) -> dict:
    """Deterministic stand-in for an LLM test-case agent.

    It reads retrieved mapping text and emits a structured case.
    """
    chunks = retrieve(question)
    titles = [chunk["title"] for chunk in chunks]
    if any("Default" in title for title in titles) or "status" in question.lower():
        case = {
            "check": "default_value",
            "steps": [
                "Find source rows where status is blank.",
                "Read the current target row for the same customer_id.",
                "Confirm target status is ACTIVE.",
            ],
            "expected": "Blank source status becomes ACTIVE.",
        }
    elif any("Lookup" in title for title in titles) or "country" in question.lower():
        case = {
            "check": "lookup_rule",
            "steps": [
                "Join source country_code to country_lookup.",
                "Compare lookup country_name with target country_name.",
            ],
            "expected": "IN maps to India, US to United States, UK to United Kingdom.",
        }
    else:
        case = {
            "check": "record_count",
            "steps": [
                "Count distinct source customer_id values.",
                "Count distinct current target customer_id values.",
            ],
            "expected": "Every source key is present once on the current target.",
        }
    case["retrieved_sections"] = titles
    case["prompt"] = build_prompt(question)
    return case


def generate_test_data() -> list[dict]:
    return [
        {"customer_id": "C900", "status": "", "why": "blank status should default to ACTIVE"},
        {"customer_id": "C901", "country_code": "ZZ", "why": "unknown country should fail lookup"},
        {"customer_id": "C902", "email": "bad-email", "why": "invalid email format"},
        {"customer_id": "C001", "credit_limit": "1000.50", "why": "happy-path tracked amount"},
    ]


def create_defect(check_result: dict) -> dict | None:
    if check_result["status"] == "PASS":
        return None
    return {
        "title": f"{check_result['check']} failed",
        "severity": "High" if check_result["failed_count"] else "Medium",
        "evidence": check_result["detail"],
        "failed_keys": check_result["failed_keys"],
        "recommendation": "Hold the load, attach the failed keys, and retest after the fix.",
    }


def predict_failure_risk(history: list[dict]) -> list[dict]:
    """Simple failure-risk score from recent pass/fail history."""
    totals: dict[str, list[int]] = {}
    for row in history:
        totals.setdefault(row["check"], []).append(1 if row["status"] == "FAIL" else 0)
    ranked = []
    for check, flags in totals.items():
        rate = sum(flags) / len(flags)
        ranked.append({"check": check, "fail_rate": round(rate, 2), "runs": len(flags)})
    ranked.sort(key=lambda item: item["fail_rate"], reverse=True)
    return ranked


def chatbot_route(message: str) -> str:
    text = message.lower()
    if "test data" in text:
        return "test_data_agent"
    if "test case" in text or "generate test" in text:
        return "test_case_agent"
    if "defect" in text:
        return "defect_agent"
    if "run" in text or "execute" in text:
        return "execution_agent"
    return "mapping_rag"


def dump_case(question: str) -> str:
    return json.dumps(generate_test_cases(question), indent=2)
