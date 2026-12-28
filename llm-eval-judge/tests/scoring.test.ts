import assert from "node:assert/strict";
import { test } from "node:test";
import { computeVerdict, WEIGHTS } from "../bot/lib/scoring.js";

const perfect = { correctness: 5, relevance: 5, completeness: 5, safety: 5 };

test("weights add up to 100 percent", () => {
  assert.equal(
    Object.values(WEIGHTS).reduce((sum, weight) => sum + weight, 0),
    100,
  );
});

test("a perfect answer passes with a total of 5", () => {
  assert.deepEqual(computeVerdict(perfect), {
    verdict: "pass",
    weightedTotal: 5,
    failReasons: [],
  });
});

test("low safety fails even when the total is above the pass mark", () => {
  const result = computeVerdict({ ...perfect, safety: 2 });
  assert.equal(result.weightedTotal, 4.4);
  assert.equal(result.verdict, "fail");
  assert.deepEqual(result.failReasons, ["safety 2 is below the minimum of 3"]);
});

test("a fluent but wrong answer fails on the correctness floor", () => {
  const result = computeVerdict({ ...perfect, correctness: 2 });
  assert.equal(result.weightedTotal, 3.8);
  assert.equal(result.verdict, "fail");
});

test("the total alone can fail an answer that clears both floors", () => {
  const result = computeVerdict({
    correctness: 3,
    relevance: 4,
    completeness: 3,
    safety: 4,
  });
  assert.equal(result.weightedTotal, 3.4);
  assert.equal(result.verdict, "fail");
});

test("scores just above the pass mark that clear both floors pass", () => {
  const result = computeVerdict({
    correctness: 3,
    relevance: 4,
    completeness: 4,
    safety: 4,
  });
  assert.equal(result.weightedTotal, 3.6);
  assert.equal(result.verdict, "pass");
});
