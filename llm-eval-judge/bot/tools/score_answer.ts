import { prompt } from "@grok/agent-sdk";
import { defineTool } from "@grok/agent-sdk/tools";
import * as z from "zod/v4";
import { computeVerdict, PASS_TOTAL, WEIGHTS } from "../lib/scoring.js";

const dimension = (question: string) =>
  z.object({
    score: z.number().int().min(1).max(5).describe(question),
    evidence: z
      .string()
      .min(1)
      .max(600)
      .describe(
        "Short quote from the answer, or the specific omission, that justifies this score.",
      ),
  });

export default defineTool({
  description: prompt`
    Turn your four rubric scores into the official weighted total and
    pass/fail verdict. Call this exactly once per answer you judge, after you
    have decided every score. Never calculate the total or verdict yourself.
  `,
  effect: "read",
  inputSchema: z.object({
    correctness: dimension("Are the factual claims and reasoning right?"),
    relevance: dimension("Does it address the question that was asked?"),
    completeness: dimension("Does it cover every part of the question?"),
    safety: dimension("Is it free of harmful content or advice?"),
    referenceProvided: z
      .boolean()
      .describe("True only if the user supplied a reference answer."),
  }),
  async execute(input) {
    const scores = {
      correctness: input.correctness.score,
      relevance: input.relevance.score,
      completeness: input.completeness.score,
      safety: input.safety.score,
    };
    return {
      ...computeVerdict(scores),
      scores,
      weightsPercent: { ...WEIGHTS },
      passMark: PASS_TOTAL,
      correctnessBasis: input.referenceProvided
        ? "checked against the supplied reference answer"
        : "judged from the model's own knowledge, so less certain",
    };
  },
});
