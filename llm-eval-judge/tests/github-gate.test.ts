import assert from "node:assert/strict";
import { test } from "node:test";
import type { GitHubComment } from "@grok/agent-sdk/channels/github";
import { shouldJudge } from "../bot/lib/github-gate.js";

function comment(body: string, login?: string, type = "User"): GitHubComment {
  return {
    id: 1,
    body,
    url: "https://github.com/sagaan01/saga/issues/1#issuecomment-1",
    htmlUrl: "https://github.com/sagaan01/saga/issues/1#issuecomment-1",
    ...(login === undefined ? {} : { author: { login, type } }),
  };
}

test("the owner mentioning the bot starts an evaluation", () => {
  assert.equal(shouldJudge(comment("@llm-eval-judge score this", "sagaan01")), true);
  assert.equal(shouldJudge(comment("@llm-eval-judge score this", "Sagaan01")), true);
});

test("the owner commenting without a mention is ignored", () => {
  assert.equal(shouldJudge(comment("score this", "sagaan01")), false);
});

test("anyone else is ignored, even with a mention", () => {
  assert.equal(shouldJudge(comment("@llm-eval-judge score this", "stranger")), false);
  assert.equal(shouldJudge(comment("@llm-eval-judge hi", "llm-eval-judge[bot]", "Bot")), false);
});

test("a comment with no author is ignored", () => {
  assert.equal(shouldJudge(comment("@llm-eval-judge score this")), false);
});
