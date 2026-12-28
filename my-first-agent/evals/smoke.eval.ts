import { defineEval } from "@grok/agent-sdk/evals";

export default defineEval({
  tags: ["smoke"],
  description: "The judge scores an answer and calls get_result.",
  async test(t) {
    await t.send("Question: What is the capital of France?\nAnswer: Paris");
    t.succeeded();
    t.calledTool("get_result");
  },
});
