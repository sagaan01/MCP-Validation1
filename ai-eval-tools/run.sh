#!/usr/bin/env bash
# Usage: ./run.sh [promptfoo|deepeval|ragas|compare]
#   no name  runs promptfoo, deepeval and ragas
#   compare  runs promptfoo on both models side by side (the small one fails some cases)
cd "$(dirname "$0")" || exit 1
export PROMPTFOO_DISABLE_TELEMETRY=1 DEEPEVAL_TELEMETRY_OPT_OUT=1 RAGAS_DO_NOT_TRACK=true
export OLLAMA_BASE_URL=http://127.0.0.1:11434

run_promptfoo() { npx --yes promptfoo@0.128.0 eval --no-cache --no-share -j 1 "$@"; }
run_deepeval() { .venv/bin/python -m pytest test_deepeval.py -s -q; }
run_ragas() { .venv/bin/python -m pytest test_ragas.py -s -q; }

case "$1" in
  promptfoo) run_promptfoo --filter-providers 7b ;;
  compare) run_promptfoo ;;
  deepeval) run_deepeval ;;
  ragas) run_ragas ;;
  "")
    failed=0
    run_promptfoo --filter-providers 7b || failed=1
    run_deepeval || failed=1
    run_ragas || failed=1
    exit $failed
    ;;
  *) echo "Unknown name: $1. Use promptfoo, deepeval, ragas or compare." >&2; exit 2 ;;
esac
