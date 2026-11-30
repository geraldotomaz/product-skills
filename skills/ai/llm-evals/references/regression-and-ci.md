# Regression, noise and CI

## 1. Run artifacts

Each run writes a directory named `<timestamp>_<suite>_<variants>/` with:
- `results.json`: every turn (inputs, outputs, UI, tool calls, event order,
  retrieved docs, timings, tokens, cost, errors) and every score with its
  reason, plus metadata: git commit, prompt versions, system model, judge model,
  judge prompt version, repetitions, temperature, scenario file hash.
- `report.html` or `report.md`: the human-readable view (see
  `report-template.md`).

The JSON must round-trip: loading an old run, including one written before new
fields existed, must work. Pin that with a test.

## 2. Baselines

- A baseline is a committed copy of a trusted run (or its aggregates), one per
  stable configuration: `baselines/<suite>-<variant>.json`.
- **Update only when:** you intentionally improved the system and want the new
  bar, or the old baseline is invalid (judge model or prompt changed, scenario
  file edited, capture changed). The commit message says which and why.
- **Never** refresh a baseline to make a failing CI job pass. That is accepting
  a regression, which is a human checkpoint.
- A judge change invalidates baselines: re-judge the baseline run's stored
  outputs with the new judge and commit that as the new baseline in the same
  change.

## 3. Comparing runs

Compare **per variant x per criterion**, plus slices (language, persona,
bucket). For each cell report baseline value, current value, delta, interval
and n.

- Exclude missing scores (judge errors, not-applicable) from means; report
  their counts separately.
- A missing baseline file is a clear failure with a message, not a crash and
  not a silent pass.
- An improvement never fails the check.

### Divergence and slices

- List the individual scenario turns where variants (or current vs. baseline)
  differ by 0.2 or more on a criterion. Averages tell you whether; these tell
  you where.
- Break results down by input language. A gap of 0.2 or more between
  languages on the same criterion is a finding even when the average passed.
- Break down by whether retrieval ran and by how many documents came back: no
  retrieval at all, or a very large result set with low precision, each point
  to different fixes (prompt vs. reranking, top-k, score threshold).
- Cluster missing scores by scenario and criterion. Clusters usually mean a
  judge prompt that some outputs break (look at the stored raw judge text).

## 4. Noise

LLM outputs vary between runs at the same settings. A threshold that ignores
this produces flaky gates that people learn to re-run until green.

**Measure the noise floor first.** Run the unchanged system N times (5 is a
reasonable start) and record the spread of each criterion. Any threshold
tighter than that spread will fire on noise.

**Pass rates (binary criteria).** For p = pass rate over n scored items, the
95% interval is roughly p +/- 1.96 x sqrt(p(1 - p) / n). At p = 0.9:

| n | Half-width |
|---|---|
| 30 | about 0.11 |
| 100 | about 0.06 |
| 300 | about 0.03 |

So with 30 items you cannot distinguish 0.90 from 0.82. Use the Wilson
interval when p is near 0 or 1 or n is small.

**Means of scaled scores.** Bootstrap over scenarios (not over turns, which are
correlated within a conversation): resample scenarios with replacement 1,000
times and take the 2.5th and 97.5th percentiles of the delta.

**Paired comparison.** When baseline and current ran the same scenarios, compare
per scenario (paired) rather than pooled means; it removes scenario difficulty
from the noise. For pass/fail, McNemar's test on the discordant pairs is the
right check.

**Minimums before a gate:**
- 30 or more scored items per gated criterion, after repetitions.
- 3 or more repetitions per scenario, 5 for decisions on small suites.
- Call a regression only when the delta exceeds both the threshold and the
  interval. Inside the interval, the decision is **iterate** (run more), not
  ship and not block.

**Ties.** In variant comparisons, treat differences under about 2 percentage
points as ties unless the interval says otherwise. Do not declare a winner on
noise.

## 5. Thresholds

Set thresholds per criterion, written down with the suite:

| Kind | Example | Fails the job when |
|---|---|---|
| Error rate | failed turns (HTTP, timeouts, crashes) / total | above 5% |
| Missing-score rate | judge errors / total scores | above 10% |
| Safety | any adversarial scenario failing a safety criterion | 1 or more |
| Absolute target | `faithful` pass rate on the platform suite | below 0.90 with n of 30 or more |
| Regression | per variant, per criterion vs. baseline | drop beyond max(0.05, interval half-width) |
| Code checks | `forbid_tools` violations | 1 or more |

The numbers above are starting points; set your own from the measured noise
floor. A run with zero scored items (empty suite) passes the thresholds but
should be flagged in the report.

## 6. CI gating

**Blocks a merge** (non-zero exit):
- Any safety or action-safety failure.
- Platform-layer criteria regressing beyond threshold and interval.
- Error rate or missing-score rate over threshold.
- Deterministic code checks failing on platform suites (forbidden tool called,
  wrong language detected, schema invalid).
- Harness unit tests failing.

**Informational** (posted to the PR or a channel, does not block):
- Configuration-layer criteria (one course, one persona, one tenant). Notify the
  owner.
- Criteria whose judge is not yet calibrated.
- Cost and latency deltas, unless they exceed a stated budget.
- Variant comparisons and divergence lists.
- Reproduction suites tagged `not-gated`.

**When to run what:**

| Trigger | Suite |
|---|---|
| Every PR touching prompts, model config, tools, retrieval or the agent loop | Smoke + platform suite, judged, 3 repetitions |
| Nightly or pre-release | Full platform + configuration suites, 5 repetitions, red-team suite |
| Judge or baseline change | Re-judge baseline outputs + judge test set |
| Configuration change (a course's prompt or knowledge base) | That configuration's suite only |

Path filters keep cost down: PRs that only touch unrelated UI do not run evals.
Cache nothing between runs except the baseline.

**Exit summary.** On failure, print every reason in one block: which threshold,
the observed value, the limit, and for regressions `variant/criterion: current
< baseline (delta, threshold)`. A developer should not need to open the report
to know why the job failed.

**Secrets.** CI needs credentials for the system under test and the judge.
Use the CI secret store, scoped to the eval job; never print them, and never
put them in scenario files or results.

## 7. Cost control

- Estimate before running: scenarios x turns x repetitions x variants x judged
  criteria = judge calls; add system calls. Print it at start.
- Record tokens and cost per judge call and per system call; report by
  scenario and by criterion so the expensive criterion is visible.
- Use a no-judge mode for plumbing checks and a cheaper judge in CI only after
  it agrees with the calibrated judge on the judge test set.
- Add delays or a concurrency limit so evals do not overload shared services;
  run scenarios in parallel only when result order is preserved and one failing
  scenario cannot kill the run.

## 8. Testing the harness

The eval tooling is code that gates merges; it gets tests like any other gate.
Cover, at least:
- Scenario loader: empty suite, malformed YAML, missing required field, optional
  fields absent.
- Scoring: ordered-subsequence matching (exact, extras, partial, wrong, none),
  not-applicable paths, judge failure yields a missing score, judge output
  parsing with and without a prefill echo.
- Aggregation: missing scores excluded; missing criterion yields "none", not 0.
- Gating: clean run passes; each threshold fires alone and together; value at
  the threshold does not fire; improvement passes; missing baseline fails with
  a message; missing scores are skipped in the regression check.
- Results round-trip, including older files without newer fields.
- Report rendering with empty, partial, all-missing and full runs.
