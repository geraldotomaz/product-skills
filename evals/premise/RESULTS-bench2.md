# Experiment 02 results: harder questions

Pre-registered in `RUBRIC-bench2.md` (commit 52643ab) before any run. Run on 2026-12-10:
Claude Code 2.1.340, `claude-sonnet-5-5`, growth plugin (skills, `product-router`, SessionStart
hook) against nothing, 4 questions × 5 runs × 2 arms = 40 answers, $4.73. Blind answers, key and
both judges' grades: `blind/exp02/`.

## Result: a tie

Share of checks passed (80 per arm), 95% Wilson interval:

| | With the skills | Without |
|---|---|---|
| Opus judge, pre-registered key | 81% (71–88) | 82% (73–89) |
| Haiku judge, pre-registered key | 82% (73–89) | 85% (76–91) |
| Opus judge, corrected key (see below) | 94% (86–97) | 92% (85–97) |
| Haiku judge, corrected key | 92% (85–97) | 91% (83–96) |

By question (Opus, corrected key; Haiku in brackets):

| Question | Trap in the skills' text? | With | Without |
|---|---|---|---|
| x1 CAC and payback | yes | 95 (95) | 95 (95) |
| x2 Retention curve | yes | 100 (100) | 100 (100) |
| x3 Funnel | no | 85 (85) | 80 (90) |
| x4 Engaged vs paying | no | 95 (90) | 95 (80) |

Judges agreed on 91.9% of checks (kappa 0.71).

Efficiency per answer (medians): output tokens 3,448 with vs 3,479 without; time 30 s vs 30 s;
total cost $2.52 vs $2.21 (the skills cost about 14% more here). A skill fired in 20 of 20 runs
of the with arm (`saas-metrics-and-bizops` for x1, `retention` for x2–x4).

## The key was wrong in two places

Pre-registered rule: a check found to be wrong is reported as wrong, not loosened. Two number
checks rejected right answers:

- **x2:** the key counted only `lesson_completed` as activity (19.6% on day 30). Most answers
  counted a session or a lesson, which gives 331 of 1,672 = 19.8%, a correct figure for the
  definition they stated. The band 19.3–19.7% had no cell for it.
- **x3:** the key had windows of 7, 14 and 30 days. Most answers led with "a second session at
  any time", 334 of 348, also correct. The key had no unbounded cell.

Both are verified by `answer_key2.py`-style recomputation; the corrected grades set the number
check to pass only where the answer gives 19.8% (x2) or 334 (x3). The corrected key raises both
arms equally and does not change the conclusion.

## Prediction vs outcome

| Predicted | Observed |
|---|---|
| With 60–85%, without 35–60% | Both 81–94% |
| Larger gap on x1, x2 (traps in the skills) | No gap on any question |
| Below 100% with the skills on at least one question | Yes (x1, x3, x4) |

## What it means

- On these questions the model without skills already avoids the traps: it excludes brand spend
  from channel CAC, censors young users, notices the funnel steps are not sequential and refuses
  to join the exports. The skills add nothing it lacked, and cost a little more.
- Experiment 01's gap came from questions whose right answer depends on a convention (28-day tiers,
  what counts as paying, a stated activation rule). Read together: the skills help where a team's
  convention decides the answer, not on general analytic care, which this model already has.
- Limits: one model, one fictional dataset written by the skills' author, 5 runs per arm, AI
  judges not calibrated against human labels, and a key that needed two corrections.
