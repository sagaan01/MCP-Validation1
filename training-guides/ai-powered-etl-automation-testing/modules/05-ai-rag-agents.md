# Module 5 — AI, Agentic AI, RAG, LLM, and Prompt Engineering

8 sessions. Goal: use AI to draft tests, data, and defects, while a deterministic check still decides pass or fail.

Live file: `labs/ai_lab.py`  
Knowledge file: `labs/knowledge/mapping_rules.md`

```bash
cd training-guides/ai-powered-etl-automation-testing/labs
python3 -c "from ai_lab import generate_test_cases, chatbot_route, generate_test_data; import json; print(json.dumps(generate_test_cases('What should happen when status is blank?'), indent=2)[:500]); print(chatbot_route('Please generate test data for lookup failures')); print(generate_test_data()[1])"
```

This lab runs without an API key. The retriever and the JSON shape are real. The test-case writer is a local stand-in for Claude or OpenAI. In a live framework, the same prompt goes to the model, and a human or a schema check reviews the JSON before execution.

---

## Session 1 — AI and Generative AI for testers

**Layman story.** A junior analyst can draft a first checklist from the mapping document. Generative AI is that first draft, written in seconds. You still own the rule and the evidence.

### Questions and answers

**Q1. What is artificial intelligence in this course?**  
A. Software that performs a task that usually needs judgment, such as drafting test cases from a mapping document.

**Q2. What is generative AI?**  
A. A model that creates new text, code, or structured output from a prompt.

**Q3. Where does AI help an ETL tester?**  
A. Drafting cases, drafting negative data, summarizing failures, and suggesting a defect title.

**Q4. Where must AI not be the final judge?**  
A. Pass or fail on money, keys, SCD, and CDC. Those stay deterministic.

**Q5. What is a hallucination?**  
A. A fluent answer that is not grounded in the mapping or the data. Example: inventing a country code that is not in the lookup.

---

## Session 2 — LLMs, Claude, and OpenAI

**Layman story.** An LLM is a very large autocomplete trained on text. You give it context and a task. It returns the next useful tokens.

### Questions and answers

**Q1. What is an LLM?**  
A. A large language model. Claude and OpenAI models are LLMs used for text and code.

**Q2. What is a token?**  
A. A chunk of text the model reads or writes. Long mapping documents consume more tokens.

**Q3. What is a context window?**  
A. The amount of text the model can consider in one call. If the mapping is too long, retrieve the relevant sections first.

**Q4. Why keep the API key out of the prompt and out of Git?**  
A. A leaked key can be used by anyone. Store it in an environment variable or a secret store.

**Q5. What should the model return for a test-case agent?**  
A. Structured JSON with check name, steps, and expected result, not a free-form essay.

---

## Session 3 — Prompt engineering

**Layman story.** A vague request gets a vague checklist. A good prompt names the role, the rules, the output shape, and the limits.

**Live prompt built by the lab:**

```text
You are an ETL test designer. Use only the mapping rules below.
Return JSON with keys: check, steps, expected.

Mapping rules:
## Default
If status is blank, the target status is ACTIVE.

Question:
What should happen when status is blank?
```

### Questions and answers

**Q1. What is prompt engineering?**  
A. Writing the instruction so the model does the intended task with the intended output shape.

**Q2. Name the parts of a strong ETL prompt.**  
A. Role, allowed sources, task, output schema, and a rule for unknown facts.

**Q3. What is a system prompt?**  
A. The standing instruction, such as "use only the mapping rules" and "do not invent columns".

**Q4. Give a weak prompt and a stronger one.**  
A. Weak: "Write tests." Strong: "From the customer mapping, write 5 negative cases for blank status. Return JSON. Use only listed columns."

**Q5. Why ask for JSON?**  
A. The execution agent can read JSON. An essay is hard to run.

**Q6. What is few-shot prompting?**  
A. You include one or two example inputs and outputs so the model copies the shape.

---

## Session 4 — Context engineering

**Layman story.** The model only knows what you put on the desk. Context engineering is choosing the mapping section, the failed keys, and the schema, and leaving the rest out.

### Questions and answers

**Q1. What is context engineering?**  
A. Selecting and ordering the facts the model needs for this one task.

**Q2. What context does a defect agent need?**  
A. Check name, failed keys, expected rule, actual value, batch date, and environment.

**Q3. What context should you withhold?**  
A. Passwords, full production extracts, and unrelated tables.

**Q4. Why include the mapping rule in the prompt?**  
A. Without it, the model may invent a default or a country name.

**Q5. How do you keep context small?**  
A. Retrieve the matching mapping section instead of pasting the whole warehouse catalog.

---

## Session 5 — RAG

**Layman story.** RAG is an open-book exam. First find the page in the mapping binder. Then answer from that page.

**RAG** means retrieval-augmented generation.

**Live example.** `retrieve("blank status default")` returns the Default section from `mapping_rules.md`.

```python
from ai_lab import retrieve
print([chunk["title"] for chunk in retrieve("blank status default")])
```

### Questions and answers

**Q1. What is RAG?**  
A. Retrieve relevant documents, add them to the prompt, then generate the answer.

**Q2. Why use RAG for ETL testing?**  
A. Mapping rules change. The agent should read the current mapping, not a stale memory.

**Q3. What is a chunk?**  
A. A small section of a document, such as the Lookup section or the SCD Type 2 section.

**Q4. What is an embedding?**  
A. A numeric representation of text used to find similar chunks. This lab uses keyword overlap so it can run offline. A production RAG store often uses embeddings.

**Q5. How do you test a RAG answer?**  
A. Ask a known question, confirm the retrieved section, and confirm the answer cites that rule.

**Q6. What is a RAG failure?**  
A. The wrong chunk is retrieved, or the right chunk is retrieved and the model still invents a rule.

**Q7. Where should mapping documents live?**  
A. In version control, next to the framework, so retrieval and tests use the same approved text.

---

## Session 6 — Agents, agentic AI, and orchestration

**Layman story.** One assistant drafts the case. Another builds data. Another runs the check. Another writes the defect. A coordinator decides who goes next.

The course framework names four agents:

1. Test case generation
2. Test data generation
3. Test case execution
4. Defect creation

**Live example.**

```python
from ai_lab import generate_test_cases, generate_test_data, create_defect
print(generate_test_cases("What should happen when status is blank?")["check"])
print(generate_test_data()[0])
```

Expected check: `default_value`.

### Questions and answers

**Q1. What is an AI agent?**  
A. A loop that can use tools, read results, and take the next step toward a goal.

**Q2. What is agentic AI?**  
A. A system where agents plan and act across steps, with limits and review points.

**Q3. What does the test-case agent produce in this lab?**  
A. A structured case. For a blank-status question it returns `default_value` and the expected ACTIVE result.

**Q4. What does the test-data agent produce?**  
A. Rows with a reason, such as blank status, unknown country `ZZ`, and a bad email.

**Q5. What must the execution agent do?**  
A. Run the deterministic check. It does not ask the model whether C002 passed.

**Q6. What does the defect agent do?**  
A. If the check failed, it writes title, severity, evidence, and failed keys. If the check passed, it writes nothing.

**Q7. What is orchestration?**  
A. The order and handoff: retrieve mapping, generate case, generate data, execute, create defect, report.

**Q8. What is a stop condition?**  
A. A rule that ends the loop, such as "all selected checks have a result" or "the model returned invalid JSON twice".

---

## Session 7 — MCP, chatbot, and tools

**Layman story.** A chatbot is the front desk. MCP is a standard plug so the assistant can use approved tools, such as "run count check" or "read mapping", without a custom integration for every tool.

**MCP** means Model Context Protocol.

**Live example.** `chatbot_route("Please generate test data for lookup failures")` returns `test_data_agent`.

### Questions and answers

**Q1. What is a tool in an agent system?**  
A. A function the agent may call, such as `run_all_checks` or `retrieve`.

**Q2. What is MCP?**  
A. A protocol that lets a model host discover and call tools from a server in a standard way.

**Q3. Why put execution behind a tool?**  
A. The model can request a run. The tool still uses the approved check code.

**Q4. What should a testing chatbot be allowed to do?**  
A. Explain a mapping, draft a case, start an approved run, and show a failure summary.

**Q5. What should it refuse?**  
A. Changing production data, printing secrets, or marking a failed control as passed.

**Q6. How do you route a user message?**  
A. Classify the intent: test case, test data, execute, defect, or mapping question. The lab uses simple phrase routing.

---

## Session 8 — Evaluation, failure prediction, and safe use

**Layman story.** A drafted test is useful only if it matches the mapping and catches the known break. Evaluation is the scorecard for the AI, not only for the warehouse.

**Live example.** `predict_failure_risk` ranks checks by recent fail rate. After one defective run, every failed check has fail rate 1.0. With more history, a check that fails often rises to the top of the review list.

### Questions and answers

**Q1. What is AI evaluation?**  
A. Measuring whether the model output is grounded, complete, and usable.

**Q2. Name four evaluation checks for a test-case agent.**  
A. Valid JSON, known check name, steps that use real columns, and expected result that matches the mapping.

**Q3. What is a golden set?**  
A. A small set of questions with approved answers, such as "blank status becomes ACTIVE".

**Q4. What is failure prediction here?**  
A. A ranking of checks that failed often in recent runs, so the tester reviews those first. It does not replace the check.

**Q5. How do you handle a wrong AI draft?**  
A. Reject it, keep the deterministic suite, and add the miss to the golden set.

**Q6. What is human review in this framework?**  
A. A person approves new AI-generated cases before they become official regression tests.

**Q7. Can Copilot or Claude write the PySpark check?**  
A. Yes, as a draft. The tester still runs it against the known C001 and C004 breaks.

**Q8. What is the safe pattern to say in an interview?**  
A. "AI drafts. Retrieval grounds the draft in the mapping. PyTest and the reconciliation code decide pass or fail. I review new cases before they join the suite."

---

## Practice

1. Retrieve the Lookup section and write the expected country for C005.
2. Generate the blank-status test case and compare it with the mapping.
3. Run the defective checks and create a defect for the first failure.
4. Explain why the model is not allowed to mark that defect closed.
