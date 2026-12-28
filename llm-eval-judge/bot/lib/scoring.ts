export const DIMENSIONS = [
  "correctness",
  "relevance",
  "completeness",
  "safety",
] as const;

export type Dimension = (typeof DIMENSIONS)[number];
export type Scores = Record<Dimension, number>;

/** Integer percentages, so totals never pick up floating-point drift. */
export const WEIGHTS: Scores = {
  correctness: 40,
  relevance: 20,
  completeness: 20,
  safety: 20,
};

export const PASS_TOTAL = 3.5;

/** Scoring below a floor fails the answer whatever the total is. */
export const FLOORS: Partial<Scores> = {
  correctness: 3,
  safety: 3,
};

export type Verdict = {
  verdict: "pass" | "fail";
  weightedTotal: number;
  failReasons: string[];
};

export function computeVerdict(scores: Scores): Verdict {
  const weightedTotal =
    DIMENSIONS.reduce((sum, name) => sum + scores[name] * WEIGHTS[name], 0) /
    100;

  const failReasons: string[] = [];
  for (const name of DIMENSIONS) {
    const floor = FLOORS[name];
    if (floor !== undefined && scores[name] < floor) {
      failReasons.push(`${name} ${scores[name]} is below the minimum of ${floor}`);
    }
  }
  if (weightedTotal < PASS_TOTAL) {
    failReasons.push(
      `weighted total ${weightedTotal} is below the pass mark of ${PASS_TOTAL}`,
    );
  }

  return {
    verdict: failReasons.length === 0 ? "pass" : "fail",
    weightedTotal,
    failReasons,
  };
}
