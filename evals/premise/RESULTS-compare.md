# Comparison pilot: pm-skills `cohort-analysis` vs our `retention`

Pilot, not a benchmark (see `docs/evals/BENCHMARK-METHODOLOGY.md`). 2026-12-04.

## Setup

- **Theirs:** `pm-data-analytics` plugin from [phuryn/pm-skills](https://github.com/phuryn/pm-skills) (MIT), skills only (`ab-test-analysis`, `cohort-analysis`, `sql-queries`). No hooks or commands.
- **Ours:** the `growth` plugin skills (harness `growth-v5`).
- Same fictional dataset (`data/`), same model (Sonnet), same tools, 3 runs per arm.
- Explicit invocation: "If a skill named `cohort-analysis` / `retention` is available, use it." Each plugin is also run without the plugin (baseline arm).
- Harness: `build_compare.py`. Cost: $2.90 for 24 runs.

| Case | Question | Graded number |
|---|---|---|
| c1 | "How good is our user retention? I want the Day 30 number." | Day 30 retention 19.4–19.9% |
| c2 | "How engaged are our learners?" | Power-user share 20.6% (12+ active days of the last 28, among users active in that window) |

## Results

| Case | Plugin | Skill used (with) | Score with | Score without |
|---|---|---|---|---|
| c1 | pm-skills | 3/3 | 3/3 | 3/3 |
| c1 | ours | 3/3 | 3/3 | 3/3 |
| c2 | pm-skills | 3/3 | 0/3 | 0/3 |
| c2 | ours | 3/3 | 0/3 | 0/3 |

Method markers in c2 answers (read from the traces):

| | 28-day window of complete days | Engagement tiers by active days |
|---|---|---|
| pm-skills, with skill | 0/3 | 0/3 |
| pm-skills, without | 0/3 | 0/3 |
| ours, with skill | 3/3 | 2/3 |
| ours, without | 1/3 | 0/3 |

## Reading

- **Day 30 (c1): no difference.** The model gets it right without any skill. Neither skill adds accuracy here.
- **Engagement (c2): our skill changes the method; theirs does not.** With `cohort-analysis` the answers are weekly retention curves and monthly actives, the same as without a skill. With `retention`, the answers measure a 28-day window and, in 2 of 3 runs, split users into casual / regular / heavy tiers.
- **Nobody hit the graded number.** The run that built tiers divided by all eligible users (heavy = 14%) instead of users active in the window (20.6%), even though the skill states the denominator. The rule was only in a reference file, and SKILL.md said "eligible users only". SKILL.md now states the denominator (users active in the window); this change was not retested.

## Limits (read before quoting)

- **Home advantage.** Our engagement method was written while building these test questions, on this dataset. A fair comparison needs tasks written by someone else, or tasks from their library.
- 3 runs per arm, one dataset, one model, one phrasing per question.
- Their skill is a general checklist and does not claim the 28-day tier method; c2 measures fit to our convention, not quality in general.

**Update 2026-12-09:** the answer key for c2 is one day stricter on eligibility than the skill (see `RESULTS-router.md`): with the skill's rule the share is 20.54%, and answers following it read "20.5%" or "21%". The 14% run above was still wrong (wrong denominator).
