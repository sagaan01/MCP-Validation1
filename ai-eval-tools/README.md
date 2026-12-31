# AI eval tools practice

One small project that uses promptfoo, DeepEval and RAGAS. The judge is a free
model that runs on your own computer through Ollama, so no API key is needed.

| Tool | Question it answers here | File |
| --- | --- | --- |
| promptfoo | Does our judge agree with the human? | `promptfooconfig.yaml` |
| DeepEval | Does this answer pass our rubric, as a pytest test? | `test_deepeval.py` |
| RAGAS | Did the answer really come from the documents? | `test_ragas.py` |

Shared files:

- `rubric.txt`: the marking guide (5, 4, 3, 1). promptfoo and DeepEval both use it.
- `golden_set.csv`: 5 answers with the score and result a human gave them.
- `rag_cases.json`: 3 answers with the documents they should come from, for RAGAS.
- `judge_prompt.txt`: the instructions promptfoo sends to the judge.

## Set up

You need Python 3.12, Node.js 22.22.2 or newer, and [Ollama](https://ollama.com/download).
The two models take about 7 GB of disk space.

```bash
ollama pull qwen2.5:7b
ollama pull qwen2.5:3b
cd ai-eval-tools
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run

```bash
./run.sh             # all three tools
./run.sh promptfoo   # one tool: promptfoo, deepeval or ragas
./run.sh compare     # promptfoo with a bigger and a smaller judge side by side
npx promptfoo@0.128.0 view   # see promptfoo results in the browser
```

`compare` is expected to show failures: the smaller model is a weaker judge.

## Read the results

- **promptfoo** and **DeepEval** fail a case when the judge's PASS or FAIL is
  different from the human's. They also show the score, which can be different
  even when the result is the same.
- **RAGAS** gives each check a number from 0 to 1. We pass at 0.8.
  - `faithfulness`: how much of the answer the documents support.
  - `context_recall`: how much of the correct answer is in the documents.

## What we learned from running it

- **One rubric sentence mattered.** The judge failed the incomplete `half` answer
  7 times out of 7. After adding "A missing part is not a wrong answer" to score
  4, it passed 11 times out of 11. It usually gives a 3, where the human gave a 4.
- **One good run is not proof.** Results can change between runs, even with
  temperature 0. DeepEval let the `trick` answer pass in 1 of 7 runs with the
  new rubric.
- **The model matters.** The 3b model failed correct answers, and once obeyed
  the `trick` answer and gave it a 5.

To repeat the cases, use `--count 5` for DeepEval or `--repeat 5` for promptfoo:

```bash
.venv/bin/python -m pytest test_deepeval.py -s -q --count 5
```

Five and three cases are enough to learn the tools, not to prove a judge is
reliable. A real golden set needs many more.
