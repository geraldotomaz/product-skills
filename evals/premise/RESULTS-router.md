# Router test (2026-12-09)

Pilot, not a benchmark (see `docs/evals/BENCHMARK-METHODOLOGY.md`). Does the front door (`product-router`, plus the `ROUTING.md` block) get a broad question to the right skill, and does the denominator rule now in the `retention` body fix the power-user share?

## Setup

- Harness: `build_router_test.py`. One test plugin named `growth` with the 7 growth skills plus `product-router`. Same fictional dataset and graders as comparison case c2.
- Question in every case: "How engaged are our learners?" Graded number: power-user share 20.6% (12+ active days of the last 28, among users active in the window).
- Cases: **r1** question only; **r2** the `ROUTING.md` block placed in the prompt (a stand-in for always-loaded `CLAUDE.md` text; `claude plugin eval` does not document whether it reads a `CLAUDE.md` in the case folder), then the question; **r3** explicit "if a skill named `retention` is available, use it", then the question.
- Sonnet, 3 runs per arm, with and without the plugin (the without arm of r2 gets the block but no skills). 18 runs, $2.47, 331 s. Run without `--keep-temp`, so traces and answers were not kept.

## Results

| Case | Skill invoked (with arm) | Power share 20.6% (with / without) |
|---|---|---|
| r1 router only | 1/3 runs, 1 call | 0/3 / 0/3 |
| r2 router + block | 3/3 runs, 2 calls each | 0/3 / 0/3 |
| r3 explicit `retention` | 3/3 runs, 1 call | 0/3 / 0/3 |

Reference, not rerun: before the router, the same question fired no skill with the growth plugin (round 4, W3: 0/3). The skills have changed since.

## Follow-up with kept traces (2 runs, $0.33)

One more run each of r2 and r3 (with arm only, `--keep-temp`), to read what the agent did.

- **r2 called `growth:product-router`, then `growth:retention`**: the route worked as designed.
- **r3 called `growth:retention`** as instructed.
- **Both answers computed the tiers exactly as the skill defines them:** 28 complete days (2–29 Nov), eligible = signed up before the window started (1,699), active in the window 1,183, inactive 516 reported on a separate line, power tier 243 of 1,183 = 20.54%. r2 wrote "20.5%", r3 rounded to "21%".
- **The answer key is one day stricter than the skill.** `answer_key.py` (g5) counts only users who signed up before 1 Nov: 241 of 1,170 = 20.60%. With the skill's rule (before 2 Nov) the share is 20.54%. The regex grader looked for "20.6", so correct answers failed.

## Reading

- **The router alone barely changed triggering** (1/3 runs called any skill).
- **The router plus the always-on block triggered every run** (3/3, two calls each), and in the run we could read, the route was router → `retention`.
- **With the skill, the denominator is now right.** Both answers read divide by users active in the window and report inactive users apart, which the one comparison run that built tiers before the fix did not (it divided by all eligible users: 14%). The 0/3 scores come from the answer key's eligibility cut-off and a strict regex, not from the agent.
- **Not shown:** whether the without arms or the router-only runs computed tiers (their answers were not kept); only 2 answers were read.

## To fix before reusing this case

Done 2026-12-09: `answer_key.py` g5 now uses the skill's rule (power share 20.54%), and the graders in `build_compare.py` and `build_router_test.py` accept 20.5–20.6% or 21%.

## Hook test (2026-12-09, 3 runs, $0.50)

Same question, plugin now shipping the `SessionStart` hook from `pipelines/hooks/` (harness `build_router_test.py --hook`, with arm only, traces kept). No routing text in the prompt.

| Run | Routing block in context | Skills called | Power share |
|---|---|---|---|
| 1 | yes | `product-router` → `retention` | pass (20.5–20.6% or 21%) |
| 2 | yes | `product-router` → `retention` | pass |
| 3 | yes | `product-router` → `retention` | pass |

The hook delivers the block in `claude plugin eval`, and with it a broad question reached `retention` and produced the right tier share in 3 of 3 runs. Compare r1 (router, no block): a skill in 1 of 3 runs.

## Limits

3 runs per arm, 2 follow-up runs and 3 hook runs, one dataset, one model, one phrasing; the block was in the prompt, not in a real `CLAUDE.md`; home advantage as in `RESULTS-compare.md`.
