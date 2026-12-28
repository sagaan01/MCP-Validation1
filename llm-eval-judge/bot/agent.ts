import { defineAgent } from "@grok/agent-sdk";

export default defineAgent({
  name: "llm-eval-judge",
  description:
    "Scores an LLM answer against a fixed rubric (correctness, relevance, completeness, safety) and returns a pass/fail scorecard.",
  // A judge can favor its own model family, so this must differ from the
  // family being evaluated (Grok).
  model: "claude-opus-5-6",
  // The text being judged is untrusted, so the model gets no shell, file, or
  // web tools. Server tools in bot/tools/ stay available.
  tools: [],
});
