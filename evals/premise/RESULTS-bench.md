# Growth pilot benchmark (2026-12-09)

Pilot, not a benchmark (see `docs/evals/BENCHMARK-METHODOLOGY.md`): one fictional dataset, one model, one phrasing per task. Chart: `docs/assets/bench-growth.svg` (`make_bench_chart.py`).

![Pilot benchmark chart](../../docs/assets/bench-growth.png)

The chart shows round 3 (blind-graded) where noted.

## Setup

- Harness: `build_bench.py 5`. With arm: one test plugin with the growth skills, `product-router` and the pipelines `SessionStart` hook, as a user installs them. Without arm: no plugin.
- Four questions asked the way a CEO would, **without naming any skill**: engagement, paying Pro customers and their value, win-back, activation metric.
- Sonnet, 5 runs per arm, 40 runs, $6.33, 974 s, `--keep-temp`. All 40 answers were recovered from the traces and graded by hand; the regex graders were only a first pass.

## Results (graded by hand)

| Task | Right answer and method means | With plugin | Without | Regex grader (with / without) |
|---|---|---|---|---|
| Engagement | Tiers from active days in the last 28 complete days, shares over users active in the window (power 20.5–21%) | **5/5** | 0/5 | 5/5 / 0/5 |
| Paying customers | Headline count 292 (failed or refunded charges excluded) | **5/5** | 2/5 | 5/5 / 4/5 |
| Win-back | Targets learners who stopped using the app (the question), with a holdout | **5/5** | 1/5 | 5/5 / 5/5 |
| Activation metric | Candidate thresholds scored against later retention and chosen by a stated rule (phi, PPV/NPV) | **5/5** | 0/5 | 5/5 / 0/5 |
| **Total** | | **20/20** | **3/20** | |

Skill reached in the with arm: 20/20. Engagement went `product-router` → `retention` in 5/5; paying went straight to `saas-metrics-and-bizops` in 5/5; win-back and activation went to `retention` (one win-back run through the router first).

Cost and time, with plugin as a share of without (geometric mean of per-task medians): **cost 126%, time 133%, turns 149%**. Per task, cost ranged from 104% (paying) to 154% (engagement).

## Summary metrics (as charted)

| Metric | With plugin | Without | Basis |
|---|---|---|---|
| Precision | 100% (10/10) | 20% (2/10) | Runs with the right key number, on the two tasks that have one: engagement (power share) and paying customers (292) |
| Method | 100% (20/20) | 15% (3/20) | Runs with the right method and scope, all four tasks |
| Right skill reached | 100% (20/20) | n/a | Plain questions, no skill named, no slash command |
| Cost | 126% (round 2: 105%) | 100% | Geometric mean of per-task median cost, with as a share of without |
| Time | 133% (round 2: 92%) | 100% | Same, wall-clock time |

## Round 2: leaner plugin (same day)

Round 1 cost 126% of the no-plugin arm. Token usage showed why: the agent did the same work in both arms (about 4 analysis scripts per answer), but the plugin put more text in context (the router, then the skill, re-read every turn) and one paying run spent ~100 s searching the disk for a reference file the skill pointed to.

Changes (commit with this file):
- `retention` condensed from ~3,600 to ~1,700 tokens, every decision rule kept; added a scope rule (answer about the population asked).
- Growth descriptions cut from ~700 to ~430–490 characters, trigger phrases kept.
- The hook block now lists `plugin: skills`, so the agent calls the skill directly; `product-router` only when unsure.
- An answer format (result first, one table, at most three caveats) in the hook and in `retention`, `saas-metrics-and-bizops`, `growth-model`.
- `saas-metrics-and-bizops`: default conventions (MRR, paying now, churn, LTV) inline, with "a plan change is not churn"; reference paths marked as relative to the skill's base directory.

With arm re-run, 5 runs per task (engagement, win-back, activation from one run; paying from a run after the churn rule was added). Without arm reused from round 1. Graded by hand as above.

| Metric | Round 1 with | Round 2 with | Without |
|---|---|---|---|
| Precision | 10/10 | 10/10 | 2/10 |
| Method | 20/20 | 20/20 | 3/20 |
| Skill reached directly (no router hop) | 15/20 | 20/20 | n/a |
| Output tokens | not computed | **87%** | 100% |
| Time | 133% | **92%** | 100% |
| Cost | 126% | **105%** | 100% |

Per task, round 2 cost: engagement 110%, paying 85%, win-back 114%, activation 114%. LTV in the paying task: $2,000–2,040 in 5/5 runs (key $2,033), better than round 1. An intermediate paying run without the churn rule gave $1,465–1,470 in 4/5 runs (it counted plan changes as churn); that run was discarded and the rule added.

Caveat: the two arms were run about an hour apart with the same model and dataset; win-back answers stayed long (600–860 words) despite the answer format.

## Quality score

Four checks per answer (number, method, scope, definitions; see `RUBRIC-bench.md`), score = share passed.

| Arm | Quality | Engagement | Paying | Win-back | Activation |
|---|---|---|---|---|---|
| With plugin, round 1 | **100%** | 100% | 100% | 100% | 100% |
| With plugin, round 2 (lean) | **100%** | 100% | 100% | 100% | 100% |
| Without | **56%** | 25% | 85% | 55% | 60% |

## Round 3: scripts, controls, blind grading

Changes: `retention` gained `scripts/retention_metrics.py` (stdlib; tiers, activation sweep, return by time dormant; column names as parameters, tested on a second export with different columns). Two **control tasks** were added where earlier pilots showed no difference: Day 30 retention with a clear definition, and a pricing-page A/B readout with an uneven split.

Runs: with plugin, 6 tasks × 5 = 30; without plugin, the 2 controls × 5 = 10 (the 4 method tasks reuse round 1's without arm). $4.60.

**Blind grading.** 60 answers (method tasks: round 3 with vs round 1 without; controls: both arms) were shuffled, stripped of skill names and convention lines, and graded by a separate agent against the rubric written before grading (`RUBRIC-bench.md`). Grades and the key: `blind/grades-round3.json`, `blind/key-round3.json`. The grader flagged four lenient calls (win-back "never-activated", Day 30 definitions, engagement definitions, win-back method); leniency favoured the without arm.

| | With plugin | Without | 95% CI (Wilson, checks) |
|---|---|---|---|
| Quality, method tasks (80 checks per arm) | **100%** | **56%** | with 95–100%, without 45–67% |
| Quality, control tasks (40 checks per arm) | 100% | 100% | both 91–100% |
| Runs passing all four checks, method tasks | 20/20 | 3/20 | with 84–100%, without 5–36% |

Per task (blind): engagement 100 vs 25, paying 100 vs 75, win-back 100 vs 65, activation 100 vs 60; Day 30 100 vs 100; A/B 100 vs 100.

Efficiency (with as % of without, geometric mean of per-task medians):

| | Output tokens | Time | Cost |
|---|---|---|---|
| Method tasks | **63%** | **83%** | **95%** (engagement 111, paying 86, win-back 100, activation 86) |
| Control tasks | 99% | 102% | **124%** (Day 30 118, A/B 130): the skill loads and adds nothing |

Absolute values per answer (geometric mean of per-task medians), as charted: method tasks, output tokens 3,180 vs 5,070, time 34 s vs 41 s, cost $0.131 vs $0.137; control tasks, cost $0.109 vs $0.088.

The script ran in 14 of the 15 runs that used `retention` (all but one win-back run) and cut output tokens most on activation (45% of the no-plugin median). On questions where the method does not matter, installed skills cost about a quarter more.

## What the without arm did instead

- **Engagement:** monthly actives (74% active in November), sessions and lessons per active learner, a note that engagement is concentrated in heavy users. No 28-day window, no tiers with a stated denominator.
- **Paying:** headline counts 292, 303, 292, 293 and 296. Three runs took the subscription snapshot or a partial payment rule as "paying".
- **Win-back:** 4 of 5 runs answered about paying subscribers and recovered MRR, not about learners who stopped using the app; all 5 recommended a holdout. The same drift as round 6.
- **Activation:** "profile plus 3 lessons in 7 days" (3 runs), "5 lessons in 7 days" and "4 lessons in 7 days", chosen by eye from retention jumps; one run reported a relative risk with an interval but no selection rule.

## Where the plugin did not help

- **Customer value (LTV):** both arms landed near $2,000–2,050 in most runs; one with-plugin run gave $1,480 (it used a higher churn estimate). Not graded as a win.
- **Holdout:** both arms recommended one in every win-back run.
- **Cost and time:** the plugin cost more on every task (104–154% of the no-plugin median) and took longer on three of four (activation took the same time).

## Limits

One fictional dataset built by the same author as the skills (home advantage); one model (Sonnet); one phrasing per task; 5 runs per arm; grading by one reader against the skills' own conventions, so "right method" partly measures fit to this library's conventions.
