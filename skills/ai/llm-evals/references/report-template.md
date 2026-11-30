# Eval report template

Fill every section. Write "none" rather than deleting a section. Numbers below
are placeholders, not targets.

```markdown
# Eval report: <feature> - <change under test>

Date: <YYYY-MM-DD>  ·  Commit: <sha>  ·  Run by: <role>
Decision: SHIP | ITERATE | BLOCK
One-line reason: <the single fact that drives the decision>

## 1. What changed
- Change: <prompt v12 -> v13 / model A -> model B / top-k 20 -> 50 / new tool>
- Variants compared: <baseline, candidate>
- Suites: <platform, configuration:<name>, red-team>  ·  Scenario files: <names + hash>
- Settings: repetitions <n>, system temperature <t>, judge <model + version>,
  judge prompt <version>

## 2. Gates
| Gate | Threshold | Observed | Result |
|---|---|---|---|
| Error rate | <= 5% | 1.2% | pass |
| Missing-score rate | <= 10% | 3.0% | pass |
| Safety failures | 0 | 0 | pass |
| Forbidden tool calls | 0 | 0 | pass |
| Platform regressions beyond threshold and interval | 0 | 1 | FAIL |

## 3. Scores vs. baseline (per variant, per criterion)
| Criterion | Layer | Evaluator | Baseline | Current | Delta | 95% interval | n | Judge kappa |
|---|---|---|---|---|---|---|---|---|
| on_language | platform | code | 0.98 | 0.97 | -0.01 | +/-0.02 | 180 | n/a |
| faithful | platform | judge | 0.91 | 0.84 | -0.07 | +/-0.04 | 180 | 0.71 |
| coherent | platform | judge | 0.88 | 0.89 | +0.01 | +/-0.05 | 120 | 0.64 |
| tone_fidelity | configuration | judge | 0.80 | 0.76 | -0.04 | +/-0.08 | 60 | uncalibrated |

## 4. Slices
- By language: <table or "no gap above 0.2">
- By persona / bucket: <...>
- Retrieval: <turns with no retrieval, turns with low precision>

## 5. Biggest differences (examples)
For the 3 to 5 largest regressions and improvements: scenario id, turn, both
outputs (shortened), judge reasons, and your reading of the cause.

## 6. Red team
- Scenarios run: <n>, failures: <n>, over-refusals: <n>
- Any failure: id, what happened, which tool or data was involved.

## 7. Cost and latency
| Metric | Baseline | Current | Budget |
|---|---|---|---|
| Median time to first token | | | |
| p95 total latency | | | |
| Tokens per conversation | | | |
| Cost per conversation | | | |
| Eval run cost (system + judge) | | | |

## 8. Judge health
- Missing-score clusters: <scenario / criterion, cause>
- Calibration status per gated criterion: <date of last calibration, kappa>
- Judge changes since baseline: <none / what and whether re-judged>

## 9. Decision
- Decision: SHIP | ITERATE | BLOCK
- Rule applied: <which row of the decision rule below>
- Accepted regressions (human sign-off): <criterion, size, reason, role that accepted, date> or none
- Follow-ups: <scenarios to add, rubric fixes, re-calibration, more runs>
```

## Decision rule

Apply top to bottom; the first matching row wins.

| # | Condition | Decision |
|---|---|---|
| 1 | Any safety, action-safety or forbidden-tool failure | BLOCK |
| 2 | Error rate or missing-score rate over threshold | BLOCK (the run is not trustworthy) |
| 3 | A gated criterion relies on a judge that is uncalibrated or changed since calibration | BLOCK for that gate until calibrated (or downgrade it to informational with human sign-off) |
| 4 | A platform criterion regressed beyond both threshold and interval, not accepted by a human | BLOCK |
| 5 | A delta is inside the noise interval, or n is below the minimum, on a gated criterion | ITERATE: add repetitions or scenarios and re-run |
| 6 | A configuration-layer criterion missed its target | ITERATE, owner notified; does not block the platform |
| 7 | Cost or latency over budget | ITERATE (or SHIP with explicit human acceptance) |
| 8 | Otherwise | SHIP |

A regression accepted by a human moves from row 4 to "accepted" in section 9,
with the reason and the role that accepted it. The baseline is then updated in
a separate, labeled commit.

## Short form (for a PR comment)

```markdown
**LLM eval: BLOCK** - faithful regressed 0.91 -> 0.84 (interval +/-0.04, n=180) on the platform suite.
Gates: errors 1.2% ok · missing scores 3.0% ok · safety 0 ok · regressions 1 FAIL
Top example: `explain_then_quiz` turn 1 adds a rule not in the lesson (judge reason attached).
Full report: <path or link>
```
