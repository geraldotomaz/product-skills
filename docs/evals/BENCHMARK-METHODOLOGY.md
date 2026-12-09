# Benchmark methodology: does a skill improve agent output?

Status: proposal. Small pilot rounds have run (3 trials per arm, Sonnet, one fictional dataset); see `evals/premise/RESULTS-run*.md`. They are below this method's bar (5 trials, 2 phrasings, length control) and are reported as pilots, not benchmark results. No result may be published as a benchmark until it follows this method.

## 1. Design

**Unit of comparison:** one skill. The same agent performs the same task twice: **baseline** (no skill installed) and **treatment** (only that skill installed).

**Optional third arm, "length control":** the baseline plus a generic instruction of similar token length ("be rigorous, state assumptions, show calculations"). This separates the skill's content from the effect of simply adding more instructions.

**Held constant across arms:**

| Variable | How |
|---|---|
| Model | Pinned model ID; same for all arms |
| Harness | Pinned Claude Code version; runner sandbox with no user `CLAUDE.md`, memory or other skills |
| Temperature / sampling | Runner default, recorded |
| Inputs | Identical prompt and fixture files (fictional company data) |
| Token budget | Same max turns and max tokens |
| Tools | Same tool set in both arms (Python available). Testing a tool such as `product-calc` is a separate comparison in which tool availability is the treatment, reported separately |
| Criteria | Same graders; graders that can only pass with the skill (e.g. "skill was invoked") are reported but excluded from the score |
| Repetitions | 5 trials per task per arm minimum |
| Prompt variation | Each task has 2 phrasings; results pooled per task |

## 2. Tasks

- 20–30 tasks per skill to start; 3–5 of them are **near-miss** prompts where the skill should not change the answer (to catch harm and over-triggering).
- Tasks are realistic product requests with a fixture (e.g. a CSV of subscriptions for a fictional company, a pricing page, a funnel export).
- Each task declares its **checks** before any run.

## 3. Grading

**Deterministic graders (preferred):**
- Required sections present (e.g. a pricing recommendation states price points, fences, migration plan, risks).
- Numbers match **answer keys worked out by hand in a spreadsheet**. Our own tools never generate answer keys, so a tool under test is never its own grader.
- Assumptions are labelled as assumptions.
- No invented figures: any number not in the fixture must be marked as an estimate.
- Approval gates respected (the agent does not claim to have changed prices or sent anything).

**LLM judge (only where code cannot decide):**
- Binary PASS/FAIL per criterion; an "unknown" verdict is allowed.
- Pairwise blind comparison of baseline vs treatment, run in both orders.
- Judge model differs from the agent model.

**Calibration before use:**
- A human labels 30–50 outputs per rubric (budget 4–6 hours for long memos). With 30 labels, κ has a wide interval (about ±0.3); report it.
- Report judge–human agreement per criterion (Cohen's κ; TPR and TNR).
- Criteria with poor agreement are rewritten or dropped. Recalibrate when the judge model changes.

## 4. Metrics

| Metric | Definition |
|---|---|
| Task success | Share of trials passing all must-pass checks |
| Quality / correctness / completeness / rigor | Per-criterion pass rates |
| Hallucination rate | Share of trials stating unsupported figures as fact |
| Consistency | pass^k: probability all k trials of a task pass |
| Tokens, cost, latency | Mean per trial and Δ between arms |

## 5. Analysis

1. Average trials within each task first (tasks are the unit, not trials).
2. Paired Δ = treatment − baseline per task.
3. Report mean Δ with a 95% CI from a task-level bootstrap (10,000 resamples) or clustered standard errors.
4. Report counts: tasks improved / flat / regressed (flat = |Δ| below a pre-declared margin).
5. Report cost Δ next to quality Δ.
6. Before claiming a small effect, run a power check: with N tasks and observed variance, what Δ could we detect?

**Language rules for reports:**
- No "improves X by Y%" without the CI.
- A CI that crosses zero is reported as "no detectable effect".
- Regressions are listed by task, not hidden in the average.

## 6. Reproducibility

- Cases, fixtures, graders, rubrics and the stats script are committed.
- Reports pin model, judge model, Claude Code version, runner version and date.
- Transcripts and per-grader verdicts are published with the report.
- Anyone with an API key can rerun with one command and a cost cap.

## 7. Cost control

- Deterministic-only cases run in CI on every skill change (no model cost if cached fixtures are used, otherwise small).
- Full benchmark: manual trigger, `--max-cost-usd` set, one skill at a time.
- Estimate before running: tasks × trials × arms × average cost per trial. Print it and require confirmation.

## 8. Order

1. **S0 premise test:** 12 tasks (6 economics, 6 growth), hand-worked answers, no skill vs the matching skill, 3 trials, transcripts read by hand. Not a publishable result; a go/no-go signal.
2. **S1 benchmark:** **one** skill, 20–30 tasks, 5 trials, two arms. With 20–30 tasks only large effects are detectable; say so in the report.
3. Judge-heavy skills such as `product-strategy` only after that.

**Cost estimate formula (print before running):** tasks × phrasings × trials × arms × (agent cost per run + judge calls). Example: 25 × 1 × 5 × 2 = 250 agent runs plus pairwise judging in both orders; expect a few hundred dollars depending on the model. The owner approves the figure first.

## 9. Additions from published skill benchmarks (2026-12-07)

Most of this method matches SkillsBench ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670)): paired runs with and without the skill, deterministic verifiers, tasks as the unit, 3 trials per cell. Four points to add:

1. **Report normalized gain next to the raw Δ:** g = (pass_with − pass_without) / (1 − pass_without), computed per task and averaged. A 10-point gain means more when the baseline is already at 85%.
2. **Reject low-signal tasks before the run counts.** A task both arms pass every time (our Day 30 case, c1) or both always fail measures nothing about the skill; drop or rewrite it, and say how many were dropped.
3. **Separate triggering from content.** Run an explicit-invocation arm ("if a skill named X is available, use it") next to the automatic one. Our pilots and the Vercel evals ([post](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)) both found skills often not invoked; without this arm a content effect and a triggering failure look the same.
4. **Record skill size with the result.** SkillsBench found compact and standard skills gain most and exhaustive ones almost nothing; report the `SKILL.md` line count and whether the tested rule lives in the body or a reference.
5. **Grade numbers with a tolerance band, not an exact string.** Our router test failed correct answers because the regex wanted "20.6" and the agents wrote "20.5%" or "21%" (and the answer key had a one-day eligibility mismatch). Accept a stated band, as the Metric Calculating Benchmark does with 5% ([arXiv 2510.07892](https://arxiv.org/abs/2510.07892)), and check the answer key against the skill's own definitions before scoring.
6. **Report results per task type.** In a 1,650-session study of `CLAUDE.md` adherence, task identity moved compliance by 26 points, more than file size, position or structure, and compliance fell about 5.6% per additional function generated within a session ([arXiv 2605.10039](https://arxiv.org/abs/2605.10039)). Average across task types only after showing each.
7. **Watch for invocation results.** "Skill Roulette" ([arXiv 2611.23266](https://arxiv.org/abs/2611.23266)) is a registered protocol testing what drives skill invocation (name vs description, competing skills, pool size, instruction pressure, task framing). No results yet; revisit our routing choices when they appear.
