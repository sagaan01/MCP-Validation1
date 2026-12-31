"""RAGAS: check answers that are supposed to come from documents."""

import asyncio
import json
from pathlib import Path

import pytest
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import ContextRecall, Faithfulness

CASES = json.loads((Path(__file__).parent / "rag_cases.json").read_text())
PASS_MARK = 0.8


async def score(case):
    # Ollama speaks the OpenAI format, so RAGAS can use it. The key is not checked.
    async with AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama") as client:
        llm = llm_factory("qwen2.5:7b", client=client, temperature=0)
        faithfulness = await Faithfulness(llm=llm).ascore(
            user_input=case["question"],
            response=case["answer"],
            retrieved_contexts=case["documents"],
        )
        context_recall = await ContextRecall(llm=llm).ascore(
            user_input=case["question"],
            retrieved_contexts=case["documents"],
            reference=case["correct_answer"],
        )
    return {"faithfulness": faithfulness.value, "context_recall": context_recall.value}


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_document_answer(case):
    scores = asyncio.run(score(case))
    results = {name: "PASS" if value >= PASS_MARK else "FAIL" for name, value in scores.items()}
    for name, value in scores.items():
        print(f"\n{case['id']}: {name} {value:.2f} {results[name]} (human: {case[name]})", end="")
    assert results == {name: case[name] for name in scores}
