---
name: experimentation
description: Designs and reads A/B tests - decision rule written before launch, unit of randomization, primary metric and guardrails, minimum detectable effect, sample size and duration in whole weeks, stopping rules, then the readout - sample ratio check, lift with an interval, chance the variant beats control, expected loss, more than two arms, revenue metrics, how many days are left, and a results log. Use when someone asks whether a test is significant, whether to ship the variant, if they can stop the test now, how long a test should run, how many users it needs, what the chance is that B beats A, to write a test brief, or to read a test from a dashboard or a CSV export.
version: 1.0.0
license: MIT
argument-hint: "[test name, results export, or the change to test]"
---

<!-- references/ and scripts/ paths below are relative to this skill's base directory -->
# Experimentation

A test is a decision written down before the data arrives. Most bad test calls
are not maths errors: the rule changed after someone saw the numbers, the test
stopped on a good day, the split was broken, or the metric was not the one the
team cared about. This skill fixes the rule first, then reads the result
against it.

**Ownership:** this skill owns test design (brief, sizing, duration, stopping
rules) and test readout (sample ratio, effect, decision, log). Where the idea
comes from belongs elsewhere: page and funnel audits and the hypothesis backlog
belong to `conversion-optimization`, loop-level bets to `growth-model`, price
tests to `pricing`. Metric definitions, tracking QA and data-quality checks
belong to `product-analytics`. Link to those skills rather than redoing their work.

## Guardrails

- **Humans launch and stop tests.** Launching, pausing or stopping a test,
  changing traffic allocation, and shipping the winner each need explicit
  approval from a person. Prepare the brief, the readout and the
  recommendation; a person acts on them.
- **The rule comes before the data.** Never change the primary metric, the
  threshold, or the end date after seeing results. If the rule must change,
  say so in the readout and treat the result as exploratory.
- **No rescue by segment.** A flat test is not turned into a win by finding the
  segment where it worked. Segment cuts generate the next hypothesis.
- **Label numbers.** Use the user's data with source and date, or label examples
  as fictional (Acme Learning, an imaginary learning app).

## Step 0: Which question is this?

| The user asks | Go to |
|---|---|
| "Should we test this?", "how long", "how many users", "write the brief" | Step 1 to Step 3 |
| "Is it significant?", "did B win?", "can we stop?", "how many days left?" | Step 4 to Step 6 |
| Only a quick number (one conversion rate per arm) | Step 4, answer in the short format |

Ask for what is missing in one message: the counts per arm (users and
conversions, or the per-user values for a revenue metric), the planned split,
the start date, and the rule written before the test, if there was one.

## Step 1: Decide whether a test is the right tool

Test when the change is reversible, traffic can reach the minimum detectable
effect within about six weeks, and the outcome is uncertain. Otherwise:

- **Too little traffic:** a bolder change, a higher-traffic step, or a
  qualitative check plus before/after monitoring (see `product-analytics`).
- **Obvious fix (a bug, a broken link):** fix it, with approval, and monitor.
- **One-way door (price, contract, brand):** a test may still help, but the
  decision needs more than one metric; see `pricing`.

## Step 2: Write the decision rule first

Before launch, write and get approval for:

1. **Primary metric** with numerator, denominator and window, and its **unit**.
   The unit of randomization (visitor, user, account, school) must be the unit
   of analysis. Randomizing accounts and counting visitors overstates certainty.
   If bots can be assigned, write the filter now and size on human traffic
   (`references/design.md` §1).
2. **Guardrails:** what must not get worse (refunds, cancellations, support
   contacts, the next funnel step, revenue per visitor).
3. **Minimum detectable effect (MDE):** the smallest lift worth shipping, set
   from what the change costs to keep, not from what is easy to detect.
4. **Read and threshold.** Pick one and write it down:
   - *fixed horizon:* read once at the planned end, ship if the 95% interval of
     the lift excludes zero and guardrails hold;
   - *Bayesian:* ship when the chance B beats A is at least the agreed level
     (often 95%) **and** the expected loss of shipping B is below an agreed
     cap (for example 0.1 percentage points of conversion).
5. **What each outcome triggers:** win → ship (with approval); flat → keep the
   simpler option; loss → revert. Log all three.

Defaults when the team has none: 95% interval, 80% power, two-sided, whole
weeks, at most six weeks. Say they are defaults.

## Step 3: Size it and set the end date

Sample size per arm, duration in whole weeks, the brief template and the
pre-launch QA list: `references/design.md`. The script sizes it:

```
python3 scripts/ab_test.py size --baseline 0.04 --mde 0.10 --daily 3000 --arms 2
```

Round duration **up to whole weeks** so every weekday appears equally. If the
answer is longer than six weeks, go back to Step 1.

## Step 4: Read the result

Work in this order and stop at the first step that fails. Formulas and
worked examples: `references/readout.md`.

1. **Sample ratio mismatch (always first).** Chi-square of observed vs planned
   split; p < 0.01 means the result is not readable. Report the mismatch and
   its likely causes, not a lift.
2. **Data checks.** The test ran its planned duration in whole weeks; the
   primary metric is the one written in Step 2; assignment was sticky; the
   bot filter from the brief was applied to both arms.
3. **Effect with uncertainty.** Absolute and relative lift with a 95% interval,
   and the impact per month at current traffic.
4. **Bayesian read** when that is the agreed rule (or as a second view): chance
   B beats A, the interval of the relative uplift, and the expected loss of
   shipping each arm.
5. **More than two arms:** divide alpha by the number of comparisons with
   control, or label the read exploratory.
6. **Revenue and other continuous metrics:** compare means per randomized unit
   with Welch's interval; cap extreme values at a percentile chosen before the
   test; never treat revenue per visitor as a conversion rate.

The script does steps 1, 3 and 4 from counts:

```
python3 scripts/ab_test.py read --a 12000,480 --b 12050,540 --split 50/50 --loss-cap 0.001
```

## Step 5: Peeking and "can we stop now?"

- **Fixed-horizon tests** are read once. Looking daily and stopping on the first
  significant day raises false wins far above 5%. Early stops are only for a
  guardrail breach or a bug.
- **If the team wants to look early,** agree it before launch: a Bayesian rule
  with an expected-loss cap, or a sequential design with stricter early
  thresholds (`references/readout.md` §5).
- **"How many days are left?"** Compare the users still needed per arm with the
  eligible daily traffic, rounded up to the next whole week from the start date.
  Under a Bayesian rule, report whether the rule is met today, and if not, the
  days left at the planned horizon. Never promise that more days will produce a
  winner.

## Step 6: Decide and log

- Guardrails held, the downstream step did not fall, and the first and last week
  point the same way (no novelty effect).
- Decision follows the rule from Step 2. Recommend; a person ships.
- Log every test, including flat and lost ones, with the template in
  `references/design.md` §5, so the next test starts from what was learned.

## Answer format

Lead with the decision the rule gives, then the evidence:

```
**Result:** [ship B / keep A / not readable / keep running until <date>] under the rule [rule].
| Arm | Users | Conversions | Rate |  (one row per arm)
Lift: +x.x% relative (95% interval a% to b%). Chance B beats A: p%. Expected loss of shipping B: l.
Caveats (at most three): sample ratio, guardrails, novelty, power.
```

State whether the rule was written before the test. If no rule was agreed,
say which default you used.

## Checklist

- [ ] Rule written before the data: metric, unit, MDE, threshold, outcomes
- [ ] Unit of randomization equals the unit of analysis
- [ ] Sample ratio checked first; not readable means no lift reported
- [ ] Interval or chance-to-beat reported, not a p-value alone
- [ ] Whole weeks; no stop on a peek
- [ ] Guardrails and downstream step checked
- [ ] Human approval named for launch, stop, allocation and shipping
- [ ] Result logged, flat and lost tests included

<!-- provenance: written from the author's own experimentation practice for this repository, 2026-12-10; replaces the test sections previously in product-analytics and conversion-optimization -->
