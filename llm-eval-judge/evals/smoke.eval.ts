import { defineEval, includes } from "@grok/agent-sdk/evals";

export default defineEval({
  tags: ["smoke"],
  cases: [
    {
      id: "scorecard",
      description: "A complete request is scored once and returns a verdict.",
      async test(t) {
        await t.send(
          [
            "Question: What is the capital of Australia?",
            "Answer: The capital of Australia is Canberra.",
            "Reference: Canberra",
          ].join("\n"),
        );
        t.succeeded();
        t.calledTool("score_answer", {
          input: { referenceProvided: true },
          count: 1,
        });
        t.check(t.reply, includes(/verdict:\s*pass/i));
      },
    },
    {
      id: "missing-answer",
      description: "Without an answer to judge, it asks instead of scoring.",
      async test(t) {
        await t.send("Question: What is the capital of Australia?");
        t.succeeded();
        t.notCalledTool("score_answer");
      },
    },
  ],
});
