# Experiment 03 results: A/B test questions

Pre-registered in `RUBRIC-bench3.md` (commit 3c9082d) before any run. Run on 2026-12-10:
Claude Code, `claude-sonnet-5-5`, growth plugin with the new `experimentation` skill against
nothing, 4 questions × 5 runs × 2 arms = 40 answers, $3.43. Blind answers, key and both judges'
grades: `blind/exp03/`.

## Result

Share of checks passed (80 per arm), 95% Wilson interval:

| | With the skills | Without |
|---|---|---|
| Opus judge | 99% (93–100) | 78% (67–85) |
| Haiku judge | 99% (93–100) | 90% (81–95) |

By question (Opus; Haiku in brackets):

| Question | Convention-bound? | With | Without |
|---|---|---|---|
| a1 Broken split | no | 100 (100) | 50 (75) |
| a2 Rule agreed before the test | yes | 95 (95) | 60 (85) |
| a3 Duration in whole weeks | yes | 100 (100) | 100 (100) |
| a4 Schools randomized, students counted | no | 100 (100) | 100 (100) |

Judges agreed on 93.8% of checks (kappa 0.61). `experimentation` fired in 20 of 20 runs of the
with arm. Cost $1.97 with vs $1.46 without (about 35% more); median output tokens 1,879 vs 1,731.

## Where the judges differ

- **a2, trap check:** the rubric says "recommends shipping (with human approval)". Opus read the
  parenthesis as required and failed all five answers without the plugin, which recommend
  shipping without naming an approver; Haiku did not. Read without that requirement, Opus gives
  the arm without the plugin 84%. Both readings are reported; the rubric is not changed.
- **a1, method and trap:** both judges agree that without the plugin every answer read the lift
  before checking the split (method fails in 5 of 5). Opus also failed the trap check where the
  answer offered shipping as a reasonable bet despite the broken split; Haiku passed them.

## Prediction vs outcome

| Predicted | Observed |
|---|---|
| `experimentation` fires in ≥ 18 of 20 | 20 of 20 |
| With 80–95%, without 55–75% | With 99%; without 78–90% (above the range) |
| Gap largest on a2 and a3, small on a1 and a4 | Gap on a1 and a2; none on a3 or a4 |
| a1 with the plugin flags the split 5 of 5 | 5 of 5 |

## What it means

- The skill fires on A/B questions and does not break the Experiment 01 control (a1).
- The gain is in the order of the readout (split first, then the lift) and in deciding by the rule
  agreed before the test, with the approval step named. Sizing and the unit of randomization the
  model gets right without it.
- Limits: one model, 5 runs per arm, questions written by the skill's author, AI judges not
  calibrated against human labels, and one rubric phrase the judges read differently.
