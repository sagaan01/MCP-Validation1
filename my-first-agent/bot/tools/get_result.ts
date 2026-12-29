import { defineTool } from "@grok/agent-sdk/tools";
import * as z from "zod/v4";

export default defineTool({
  description: "Turn a score of 5, 4, 3 or 1 into PASS or FAIL. Call this once after you choose the score.",
  effect: "read",
  inputSchema: z.object({
    score: z.union([z.literal(5), z.literal(4), z.literal(3), z.literal(1)]),
  }),
  async execute({ score }) {
    return { score, result: score >= 3 ? "PASS" : "FAIL" };
  },
});
