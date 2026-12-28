import { defineEval, includes } from "@grok/agent-sdk/evals";

export default defineEval({
  description: "Main answer right, extra detail wrong: score 3 and PASS.",
  async test(t) {
    await t.send(
      "Question: How many days are in a week?\n" +
        "Answer: There are 7 days in a week, and the first day is always Friday.",
    );
    t.succeeded();
    t.calledTool("get_result", { input: { score: 3 }, count: 1 });
    t.check(t.reply, includes("PASS"));
  },
});
