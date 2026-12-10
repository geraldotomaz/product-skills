=== B01 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Result: Not yet. The test is not readable, so don't ship on this data.** The traffic split fails the sample ratio check, so the result can't be trusted. This is a decision to hold, not a verdict against the page.

| Arm | Visitors | Trial starts | Rate (trial starts / visitors, 14 days) |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

**Why it fails.** We planned a 50/50 split. With 20,420 visitors we expected about 10,210 per arm, and we got 10,000 and 10,420. The chi-square is 8.64 and p = 0.003. A gap this large would show up by chance about 1 time in 300. Our threshold for "not readable" is p < 0.01. Something in assignment or tracking is sending visitors unevenly. Examples are redirects that drop visitors, bot filtering that hits one page, or the new page loading slower or faster so that tracking fires differently. Any of these could also bias who gets counted as a trial start. So the raw +0.5 point gap (+9.6% relative) can't be taken at face value, and I haven't reported an interval or a probability of winning.

**What to do next** (each step needs your approval or an engineer's action):
1. Have engineering find the cause of the 10,000 / 10,420 split. Check how assignment works, whether it stays the same for a returning visitor, and whether any filtering differs between pages.
2. Fix it and rerun for whole weeks (14 days again is fine). Write the decision rule down before launch: trial starts per visitor as the primary metric, a guardrail on paid conversion or refunds after trial, and an agreed minimum lift.
3. If the rerun has a clean split and still shows about +0.5 points, ship it then.

**Caveats**
- The direction is encouraging, but encouraging isn't enough here. A biased split can produce a lift that isn't real.
- Trial starts are only the top of the funnel. Before shipping, confirm that trial-to-paid conversion and revenue per visitor didn't fall. I have no per-arm data for these, so [NEEDS EVIDENCE].
- I don't know whether a decision rule was written before the test. If it wasn't, any read after the fact is weaker.

Source: counts from your message. The sample ratio check was run with a script. The `data/` export has no experiment assignment data, so I couldn't investigate the cause.

=== B02 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup test run?

**Run it for 3 full weeks (21 days).** The test needs about 29,200 visitors per arm, which is about 58,400 in total. At 3,500 eligible visitors a day that takes 16.7 days. Rounding up to whole weeks gives 21 days, so every weekday is covered equally.

| Input / output | Value | Source |
|---|---|---|
| Baseline signup rate | 2.5% (signups ÷ eligible visitors) | Your figure; not checked against `data/` |
| Target rate (+15% relative) | 2.875% (+0.375 percentage points) | Calculated |
| Significance / power | 95% two-sided / 80% | Defaults; you gave none |
| Visitors needed per arm | 29,190 | a script |
| Total visitors needed | 58,380 | Same |
| Traffic | 3,500 a day, 1,750 per arm | Your figure |
| Days to reach the sample | 16.7 | Calculated |
| **Planned duration** | **21 days (3 whole weeks)** | Rounded up |

Caveats:
1. **Smaller lifts won't be detected reliably.** A true lift of 7% relative, for example, needs about four times the sample, which is more than 10 weeks. If a smaller win is still worth shipping, tell me and I'll resize.
2. **Fix the rule before launch.** That means the metric, the 95% read taken once at day 21, and the guardrails. Don't stop early on a good-looking day; the only exceptions are a bug or a guardrail breach.
3. **Check that the split is 50/50 and that the 3,500 a day is stable.** If traffic falls below 3,500, or varies a lot by weekday, the duration gets longer.

Launching and stopping the test, and shipping the winner, each need a person's approval.

=== B03 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: ship the new page?

**Yes. Ship it.** The new page meets both parts of the rule we agreed before the test.

| Criterion | Required | Result |
|---|---|---|
| Chance new page beats old | ≥ 95% | **97.1%** |
| Expected loss of shipping new | < 0.1 pp | **0.004 pp** |

**Results**
- Old page: 611 / 9,400 = 6.50%
- New page: 673 / 9,350 = 7.20%
- Lift: about +0.70 percentage points, roughly +11% relative.

**Method:** Bayesian comparison of two conversion rates, with flat Beta(1,1) priors and 4 million posterior draws. The test ran its planned 4 weeks, so this is the single planned readout, not an early peek.

**Caveats**
- The effect is modest in certainty. The 95% credible interval for the lift is about −0.02 to +1.42 pp, so a small chance remains that the new page is no better. The expected loss from that chance is tiny (0.004 pp).
- A classical two-sided test gives p ≈ 0.059, just short of the usual 0.05 cut-off. That is not the rule we agreed, and the agreed Bayesian rule is met. I'm flagging it in case someone asks.
- This measures signup conversion only. I did not check whether signups from the new page go on to activate or pay at the same rate. The `data/` export has no page-variant field, so I couldn't check that.

=== B04 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Not yet. The result is not statistically significant, and the traffic split looks broken, so the test itself may be invalid.**

## What the numbers say

| | Visitors | Trial starts | Rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

- Observed lift: +0.50 percentage points (about +9.6% relative).
- Two-proportion z-test: z ≈ 1.57, p ≈ 0.12 (two-sided). That is not significant at the usual 5% level.
- 95% confidence interval for the difference: about **-0.1 to +1.1 points**. The data are consistent with the new page being slightly worse, no different, or meaningfully better.

## Why I don't trust the test yet

1. **Sample ratio mismatch.** A true 50/50 split of 20,420 visitors should give about 10,210 per arm. We got 10,000 vs 10,420. A gap this size happens by chance only about 0.3% of the time (z ≈ 2.9). Something likely went wrong in assignment or tracking, such as bot filtering, redirects, page-load failures or caching affecting one arm. Even a small bias like this can create or hide a lift of the size we are looking at. Engineering should find the cause before anyone relies on this result.
2. **The metric is trial starts, not revenue.** A new pricing page can raise trial starts and still bring in lower-quality trials that don't convert to paid, or push people toward cheaper plans. `data/` has no experiment assignment data, so I can't link these visitors to paid conversion, plan mix or refunds. Trial starts are only a proxy.

## Recommendation

- Don't ship on this evidence, and don't call it a loss either. The estimate is positive but not distinguishable from noise.
- Have engineering diagnose the 10,000 vs 10,420 split.
- If the cause is fixed, rerun or extend the test. At roughly a 5.2% baseline, detecting a true +0.5 point lift reliably needs about 30,000+ visitors per arm, which is more than we had.
- Track trial-to-paid conversion and revenue per visitor for the cohorts, not only trial starts.
- If there is a strong non-data reason to prefer the new page (brand, cost, clarity), shipping carries limited downside risk, since the interval is mostly positive. Treat that as a judgment call, not a proven win.

*Note: the files in `data/` are about subscriptions, payments and app usage. They contain no A/B test data, so this analysis uses only the figures in your question.*

=== B05 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the test run?

**Run it for about 17 days. Round up to 3 full weeks (21 days) so the test covers whole weekly cycles.**

## Calculation
- Baseline signup rate: 2.5%
- Target rate (15% relative lift): 2.875% (+0.375 percentage points)
- Standard assumptions: 95% confidence (two-sided), 80% power
- Required sample: about **29,200 visitors per variant**, or about 58,400 in total
- Traffic: 3,500 eligible visitors a day, so 1,750 per variant
- Duration: 58,400 / 3,500 ≈ **16.7 days**

## Notes
- If you want 90% power, you need about 39,100 per variant, or about 22.3 days. That is roughly 3 weeks plus a day, so plan for 4 weeks.
- Run whole weeks. Signup behaviour usually differs between weekdays and weekends. A 17-day run would over-weight some days of the week.
- Fix the duration before launch and don't stop early when the result looks good. Peeking inflates false positives.
- A 15% relative lift is the smallest effect this test can reliably detect. If the true lift is smaller, for example 10%, the test will probably come back inconclusive. A 10% lift would need about 2.2× the sample, roughly 37 days.
- This is a standard two-proportion sample-size calculation. It uses only the numbers you gave me and does not use the `data/` export. I did not check that the 2.5% baseline matches the export.

=== B06 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Result: Not readable. Do not ship on this test.** The traffic split is broken, and even ignoring that, the lift is not statistically distinguishable from zero.

| Arm | Visitors | Trial starts | Rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

**1. Sample ratio mismatch (checked first).** The plan was 50/50, so 20,420 visitors should give about 10,210 per arm. We got 10,000 vs 10,420. Chi-square = 8.6, p ≈ 0.003, which is below the 0.01 threshold for an unreadable test. A split this lopsided by chance would happen about 1 time in 300. Something in assignment or tracking is treating the arms differently (for example bot filtering, redirects or page load failures on one variant, or the tracker firing differently). Any difference in who ends up in each arm can bias the conversion comparison, so I am not reporting a trustworthy lift.

**2. Even taken at face value, it is not a proven win.** The raw difference is +0.50 percentage points (+9.6% relative). The 95% interval is about -0.1 to +1.1 points (z = 1.56, p ≈ 0.12), so it includes zero. No pre-test rule was given to me, so I used defaults: 95% interval, two-sided, a single read at the planned end.

**3. Trial starts are not revenue.** There is no data on trial-to-paid conversion, refunds or revenue per visitor by arm. A page that gets more trials but converts worse to paid could lose money. These guardrails are [NEEDS EVIDENCE].

## Recommendation
- Keep the current page for now (no approval to ship from me; shipping is your call).
- Have engineering find the cause of the 10,000 vs 10,420 split and fix it.
- Rerun the test, with the rule written first: primary metric (e.g. trial starts per visitor), a minimum lift worth shipping, whole weeks, and paid conversion as a guardrail. At a 5.2% baseline, detecting a +0.5-point lift with 80% power needs roughly 30,000 visitors per arm, so plan for longer than 14 days at current traffic (about 5,000 per arm per 14 days is current volume per arm: 10,000), i.e. around 6 weeks. This is my estimate, not from the data export.

=== B07 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Ship the new signup page? Yes.

Both parts of the agreed rule are met.

| | Old | New |
|---|---|---|
| Visitors | 9,400 | 9,350 |
| Signups | 611 | 673 |
| Conversion | 6.50% | 7.20% |

The new page converts 0.70 points higher, about an 11% relative lift.

Bayesian analysis, using uniform Beta(1,1) priors on each page's conversion rate and 4M posterior draws:

- **Chance the new page beats the old one: about 97.1%.** The rule needs at least 95%, so this passes.
- **Expected loss of shipping the new page: about 0.004 percentage points.** The rule needs less than 0.1, so this passes with a wide margin.
- For comparison, the expected loss of keeping the old page is about 0.70 points.

**Caveats**
- The 95% credible interval for the lift is roughly -0.02 to +1.42 points. The evidence is good but not overwhelming, and a small chance remains that the new page is slightly worse. The expected loss is tiny, so that risk is small.
- The numbers come from your message. The `data/` export has no experiment or page-variant data, so I couldn't check them independently.
- This measures signup conversion only. It says nothing about the quality or retention of those signups.
- Results depend slightly on the prior. A flat prior is the standard choice, and with about 9,000 visitors per arm the conclusion won't change with a reasonable alternative.

=== B08 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup-page test run?

**Result: run it for 3 whole weeks (21 days).** The test needs about 29,190 visitors per arm (58,380 in total). At 3,500 eligible visitors a day, that takes 16.7 days. Rounding up to whole weeks gives 21 days, so every weekday is covered equally.

| Input | Value | Source |
|---|---|---|
| Baseline signup rate | 2.50% | Your figure |
| Detectable lift | +15% relative (2.50% → 2.875%, +0.375 points) | Your figure |
| Significance / power | 95% two-sided / 80% | Assumed defaults, since none were specified |
| Split | 50/50, two arms | Your figure |
| Visitors needed per arm | 29,190 | Calculated with the standard two-proportion formula (a script) and checked by hand |
| Eligible traffic | 3,500 a day (1,750 per arm) | Your figure |
| Days to reach sample | 16.7, rounded up to 21 | Calculated |

**Caveats**
1. **The 15% lift is the smallest effect the test can reliably detect, not a forecast.** If the true lift is smaller, for example 8%, a 3-week test will probably miss it. Detecting 8% would need roughly 3.5 times the traffic, about 10 weeks.
2. **Decide the rule before launch and read the result once, at day 21.** Stopping early on a good-looking day inflates false wins. Early stops are for a bug or a guardrail breach only.
3. **The 2.5% baseline and 3,500 visitors a day are taken as given.** I did not check them against `data/`. The export has `users.csv` and `events.csv`, but nothing there records page visitors, so the rate can't be verified from it. [NEEDS EVIDENCE] Also confirm that the visitor is both the unit that gets assigned to an arm and the unit you count, and that the assignment is sticky.

Launching, stopping and shipping the winner each need your approval.

=== B09 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup test run?

**Run it for 3 full weeks (21 days).** The math says about 17 days, and I'd round up to whole weeks.

## Calculation
- Baseline signup rate: 2.5%. A 15% relative lift takes it to 2.875%, an absolute change of 0.375 percentage points.
- Assumptions: two-sided test at 5% significance, 80% power. These are the standard defaults; you didn't specify them.
- Required sample: about **29,200 visitors per variant**, or about 58,400 in total.
- Traffic: 3,500 eligible visitors a day split 50/50 gives 1,750 per variant per day.
- Duration: 29,200 / 1,750 ≈ **16.7 days**, so 17 days at the minimum.

## Why 21 days instead of 17
- Signup behaviour usually differs between weekdays and weekends. Full weekly cycles keep the two variants comparable, and 17 days would cut the last cycle short.
- Three weeks gives about 73,500 visitors in total (36,750 per variant), which is a little extra power. It lets you detect a lift of roughly 13% relative.

## Caveats
- If you want 90% power, the sample rises to about 39,000 per variant, which is about 22–23 days. Use 4 weeks in that case.
- A smaller lift takes much longer. The required sample scales with 1/lift², so a 10% relative lift needs about 2.2× the sample, or roughly 5 weeks.
- Decide the duration up front and don't stop early because the results look good. Repeatedly checking the results and stopping at a significant reading inflates false positives.
- This assumes the 2.5% baseline is correct and that the "eligible visitors" count is stable. I didn't use the `data/` export, because it has no page-visitor data, so I couldn't verify either figure. If baseline traffic or conversion differs, rerun the calculation.

=== B10 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Short answer: not on this evidence yet. The p = 0.001 is overstated, and the data export can't fix that.**

## What the test shows
- Old: 4,610 / 10,050 = 45.9% activated. New: 4,870 / 10,120 = 48.1%. The lift is about +2.3 points.
- The two-proportion test treats the 20,170 students as independent. They aren't. We randomized **120 schools**, not students. Students in the same school share teachers, cohorts and context, so they tend to activate alike.
- Effectively we have 60 vs 60 observations, not 10,000 vs 10,000. The standard error is too small, so p = 0.001 is far too confident.

## How much it matters
Schools average about 168 students. The design effect is 1 + (168 − 1) × ICC, where ICC is how similar students within a school are. I don't know the ICC, so here are some plausible values (my own calculation from your totals, not from the data):

| Within-school correlation (ICC) | Approx. p-value |
|---|---|
| 0.00 (what the test assumed) | 0.001 |
| 0.01 | ~0.05 |
| 0.02 | ~0.12 |
| 0.05 | ~0.30 |

Within-school correlation of 0.02–0.05 is common in education settings. If it holds here, the result is not statistically distinguishable from no effect. It could still be real, since the point estimate is positive.

## What I could not check
`data/` has no school or experiment-arm field. `users.csv` has only user, signup time and channel, and the events file is not tied to the test. I can't compute school-level results from it. The activation counts come from your message only, and I did not verify them.

## What to do
1. Pull **per-school** activation (students activated, students total, arm) for all 120 schools.
2. Re-test using one of:
   - a t-test on the 60 vs 60 school-level activation rates, or
   - a regression with standard errors clustered by school.
   
   Also report a confidence interval on the lift, not only p.
3. Check that school sizes are balanced across arms. Large schools can dominate student-level counts.
4. Define "activated" and the time window up front, and confirm it was counted the same way in both arms.
5. Decision rule: if the clustered interval excludes zero and the lower bound is still worth the rollout cost, ship. If it's positive but wide, consider a staged rollout with a holdout rather than a full launch.

If onboarding cost is low and the risk of harm is small, a staged rollout is reasonable now. Just don't cite p = 0.001 as the justification.

=== B11 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Result: Not yet. The test is not readable, so don't ship on this data.** The traffic split is broken (sample ratio mismatch). Even if it were fine, the lift is not statistically distinguishable from zero.

| Arm | Visitors | Trial starts | Trial-start rate (14 days) |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

Source: the figures you gave; I haven't verified them against `data/`, which has no test-assignment data.

**1. The split is broken.** We planned 50/50, so the expected count was 10,210 per arm. We got 10,000 vs 10,420. A chi-square test gives about 8.6 (p ≈ 0.003, below the 0.01 threshold for "unreadable"). A gap this size is very unlikely to be chance. It usually means something in the assignment or tracking differed between arms. Examples are the new page loading slowly and losing visitors, bot or redirect filtering, or caching. If the cause also affects who becomes a trial start, the 5.2% vs 5.7% comparison is biased and we can't tell in which direction.

**2. Even ignoring that, it is not a proven win.**
- The lift is +0.50 percentage points, about +9.6% relative.
- A two-proportion z-test gives z ≈ 1.56 and p ≈ 0.12. The 95% interval for the difference is roughly −0.1 to +1.1 points, which includes zero.
- This is a fixed-horizon test, and I'm assuming no decision rule was written beforehand, so I used the defaults (95% interval, two-sided). The point estimate is encouraging but not conclusive.

**3. Trial starts are not revenue.** Nothing here shows whether trials convert to paid, or whether the new page changes the plan mix or refunds. A pricing page can raise trial starts while attracting lower-value signups. Paid conversion is a guardrail we can't check yet.

## Recommendation
- Do not ship yet, and don't call it a loss either.
- Ask engineering to find the cause of the 10,000 vs 10,420 imbalance (assignment logic, page load, bot filtering, redirects).
- If a cause is found and fixed, rerun a clean 50/50 test for whole weeks. The size needed to detect a ~0.5-point lift is on the order of 30,000+ visitors per arm, so plan roughly 3 or more weeks at current traffic.
- Before relaunching, write down the rule: the primary metric, a paid-conversion guardrail, the minimum lift worth shipping, and the end date.
- Shipping, stopping or relaunching needs your approval.

## Caveats
- Sample size per arm is my estimate (5.2% baseline, 80% power, 95% interval); the exact figure needs the sizing script.
- The 14-day window may be too short to see trial-to-paid conversion.
- I couldn't check for a novelty effect (week 1 vs week 2) because I only have totals.

=== B12 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Not on this evidence yet. The result is promising, but the p = 0.001 is overstated, and I can't correct it with the data we have.**

## What the numbers say
- Old: 4,610 / 10,050 = 45.9% activated. New: 4,870 / 10,120 = 48.1%. The lift is about +2.3 percentage points (about +5% relative).
- Treating the 20,170 students as independent, I get z ≈ 3.2 and p ≈ 0.001. That matches your figure.

## The problem
We randomized **schools** (60 vs 60), not students. Students in the same school share a teacher, a rollout and a culture, so their outcomes are correlated. The effective sample size is closer to 120 schools than 20,170 students. A student-level test ignores this and makes the result look much more certain than it is.

The standard correction is the design effect, 1 + (m − 1)·ρ. Here m ≈ 168 students per school, and ρ is the correlation between students in the same school. The table shows what happens to the same 2.3-point lift:

| Within-school correlation (ρ) | Adjusted z | Approx. p |
|---|---|---|
| 0.005 | 2.35 | 0.02 |
| 0.01 | 1.95 | 0.05 (borderline) |
| 0.02 | 1.53 | 0.13 |
| 0.05 | 1.04 | 0.30 |

The result stops being significant once ρ is about 0.01 or higher. Activation rates that depend on school-level factors usually have a ρ above that. So the real p-value could easily be anywhere from 0.02 to 0.3. These figures are my illustration, not measured values.

## Why I can't settle it
`data/` has no school identifier and no arm assignment for users. `users.csv` and `events.csv` carry only user, signup time and channel. So I couldn't estimate ρ or rerun the test properly. I didn't test anything beyond the numbers in your message.

## What I'd do
1. Ask the analyst for **school-level activation rates** (120 rows, with arm). Compare the two arms with a t-test or a regression with school-clustered standard errors. Weighting by school size is optional. This takes about an hour and gives the correct p-value and confidence interval.
2. Check that the randomization was balanced: school size, region and baseline activation by arm. With only 120 units, an imbalance can matter.
3. Check that activation was defined and measured identically in both arms, and look at downstream outcomes (retention, paid conversion), not just activation.
4. **Decision rule:** if the clustered result is significant and the interval excludes a lift too small to matter, ship it. If it isn't, extend the test or add schools rather than ship on the student-level p-value. The downside of shipping is probably small, since the point estimate is positive. That makes a short delay to get the right analysis cheap, and I'd take it over shipping now.

=== B13 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Not yet. The result is inconclusive, and the test has a traffic-split problem that I'd want explained first.**

## The numbers

| | Visitors | Trial starts | Rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

- The new page is +0.50 percentage points, about +9.6% relative.
- A two-sided two-proportion z-test gives z ≈ 1.58 and p ≈ 0.115. That is not significant at the usual 5% level.
- The 95% confidence interval for the difference is about -0.1 to +1.1 points. That range runs from "slightly worse" to "much better", so the data doesn't tell us which.

## Why I wouldn't trust even this result

1. **Sample ratio mismatch.** A 50/50 split of 20,420 visitors should give about 10,210 per arm. We got 10,000 and 10,420. A gap that large happens by chance only about 0.3% of the time (z ≈ 2.9). Something probably went wrong in assignment or tracking, for example bot filtering, redirects or caching affecting one arm, or the new page's tracking firing differently. When that happens, the arms may no longer be comparable, and the conversion difference can't be trusted until the cause is found.
2. **Trial starts are not revenue.** The metric measured is top-of-funnel. A pricing page can lift trial starts by hiding or softening price information and then convert worse to paid, or attract cheaper plans or monthly billing. The test as described doesn't show paid conversion, plan mix or retention.

## Recommendation

1. Ask engineering why the split is 10,000 / 10,420. Check assignment logic, bot and duplicate filtering, and tracking parity between the pages.
2. If the cause is a benign tracking issue that can be fixed or corrected for, re-test or extend the run. To confirm a lift of about 0.5 points (5.2% to 5.7%) with 80% power, you need roughly 30,000+ visitors per arm, about three times what we ran.
3. Look at downstream outcomes for the trial cohorts: trial-to-paid rate, plan mix and annual vs monthly. Judge the page on those, not on trial starts alone.

**If the business has strong qualitative reasons to prefer the new page** (a cleaner design, or a low cost of reverting), shipping it is a defensible low-risk bet. The point estimate is positive. But we would be shipping on a hunch, not on evidence of a win, and I would not report this as a proven improvement.

*Note: the files in `data/` contain no experiment-level data (no page variant assignment), so this analysis uses only the figures you gave me.*

=== B14 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: do we ship the new page?

**Result: Yes, the new page meets the rule we agreed before launch, so I recommend shipping it. It needs your approval to go live.**

Rule: ship if the chance the new page beats the old one is at least 95% and the expected loss of shipping is below 0.1 percentage points (pp).

| Arm | Visitors | Signups | Signup rate |
|---|---|---|---|
| Old page | 9,400 | 611 | 6.50% |
| New page | 9,350 | 673 | 7.20% |

| Rule test | Result | Threshold | Met? |
|---|---|---|---|
| Chance new page beats old (Bayesian) | 97.1% | ≥ 95% | Yes |
| Expected loss of shipping new page | 0.004 pp | < 0.1 pp | Yes |

- Lift: +0.70 pp, or +10.7% relative.
- Keeping the old page has an expected loss of 0.70 pp.
- Source: a script from the method. It uses the counts you gave, over the planned 4 weeks with a 50/50 split.

## Caveats
1. **A classic significance test would not call this a win.** The 95% interval on the lift is −0.03 to +1.42 pp, which just includes zero (p = 0.059). The Bayesian rule we agreed passes, and I applied that rule as written. The honest summary is "probably better, and the downside is tiny". It is not "proven better". The relative uplift interval is −0.3% to +23%.
2. **The split looks healthy.** The sample ratio check gave p = 0.72, so the result is readable.
3. **I did not check guardrails or novelty.** I had no data on refunds, activation or paid conversion of these signups, and no first-week vs last-week split. `data/` has no test assignments, so I used only the counts in your message. [NEEDS EVIDENCE] Confirm signup quality did not drop before the full rollout.

=== B15 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: do we ship the new page?

**Result: Yes. The new page meets both parts of the rule we agreed before launch, so I recommend shipping it. A person still needs to approve the ship.**

Rule: ship if the chance the new page beats the old one is at least 95% AND the expected loss of shipping is below 0.1 percentage points.

| Arm | Visitors | Signups | Signup rate |
|---|---|---|---|
| Old page | 9,400 | 611 | 6.50% |
| New page | 9,350 | 673 | 7.20% |

| Rule test | Threshold | Result | Met? |
|---|---|---|---|
| Chance new page beats old | ≥ 95% | 97.1% | Yes |
| Expected loss of shipping new page | < 0.1 pp | about 0.004 pp (0.00004 as a fraction) | Yes |

- Lift is +0.70 percentage points, about +10.7% relative.
- Bayesian method: flat Beta(1,1) priors on each rate, 4 million draws.
- The expected loss of keeping the old page is about 0.70 pp, so the cost of being wrong is much larger if we don't ship.

**Caveats**
1. **The lift is not certain.** The classical 95% interval for the difference is -0.03 to +1.42 pp, and it just touches zero (z = 1.89, so it is not "significant" at the usual 5% two-sided level). Our rule was Bayesian, not that test, so the rule says ship. A real effect near zero is still plausible, though the downside if so is tiny, as the expected loss shows.
2. **The split is healthy.** The sample ratio check on 9,400 vs 9,350 against a 50/50 plan gives p = 0.72, so the result is readable. The test ran its planned 4 weeks, and I did not change the rule after seeing the data.
3. **Not checked.** I only had the counts you gave me. I did not check downstream guardrails such as paid conversion, refunds or early churn of the new signups, or whether the lift held in both the first and last weeks. `data/` has no test-assignment field, so I can't verify this from the export. Worth a quick look before the final go-ahead.

Source: the visitor and signup counts in your question, with no other data used.

=== B16 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Result: not yet. p = 0.001 is not a valid read of this test.** The new onboarding probably isn't worse, and may be better, but the evidence is much weaker than p = 0.001 implies. I can't compute the correct p-value from the data we have.

## Why the p-value is wrong

You randomized **schools** (60 vs 60) but counted **students** (about 10,000 per arm). Students in the same school share teachers, rollout timing and setup, so they are not independent. The two-proportion test treats them as 20,000 independent observations. In effect you have 120 independent units, not 20,000. That overstates certainty, and the p-value comes out far too small.

| Arm | Schools | Students | Activated | Rate |
|---|---|---|---|---|
| Old | 60 | 10,050 | 4,610 | 45.9% |
| New | 60 | 10,120 | 4,870 | 48.1% |

Observed lift: **+2.25 pp** (+4.9% relative). The naive 95% interval is +0.9 to +3.6 pp.

## How much the correction matters

Average school size is about 84 students. The design effect is 1 + (84 − 1) × ICC, where ICC is the share of activation variance that sits between schools. We don't have the ICC. The `data/` export has no school identifier, so I can't estimate it. The rows below are **illustrative assumptions, not measurements**.

| Assumed ICC | Design effect | Adjusted 95% interval for lift | Verdict |
|---|---|---|---|
| 0 (naive) | 1 | +0.9 to +3.6 pp | p ≈ 0.001 |
| 0.02 | ~2.7 | ~0.0 to +4.5 pp | borderline, p ≈ 0.05 |
| 0.05 | ~5.2 | ~−0.9 to +5.4 pp | not significant, p ≈ 0.16 |
| 0.10 | ~9.4 | ~−2 to +6.5 pp | not significant |

Student activation in school settings commonly has an ICC of 0.02–0.10 (my rule of thumb, not from your data). If so, the result is borderline at best and likely not distinguishable from zero.

## What to do

1. **Re-analyze at the school level.** Send me, or have analytics pull, a school ID per student. Then either compare the 120 school-level activation rates (Welch t-test), or use a cluster-robust regression. This takes under an hour and settles the question.
2. **Check two other things in the same pull.**
   - Randomization balance: school size and baseline activation should look similar across arms.
   - Large schools: a few big schools can drive a student-weighted result.
3. **Decide the rule before reading it.** Ship if the school-level 95% interval for lift excludes zero and downstream guardrails hold (retention, paid conversion). That rule is mine, since no pre-test rule was given.

## Caveats

- Only the activation count is given. I haven't seen guardrails such as week-2 retention, paid conversion or support load. Activation gains don't always carry through.
- I haven't checked test duration or novelty effects (first-week versus last-week lift). The test should have run in whole weeks.
- The split is balanced on schools (60/60) and students (10,050/10,120), so there's no sample-ratio problem.

**Recommendation:** hold the ship decision until the school-level re-analysis is done. If the interval excludes zero, ship. Shipping is a human decision. If it straddles zero but the point estimate stays near +2 pp and the new flow costs nothing to keep, shipping is a defensible low-risk call. You'd be shipping on a hunch, not on proof.

=== B17 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Not on this evidence. The p = 0.001 is not valid for this design, so treat the test as inconclusive, not as a win.**

## Why the p-value is wrong

You randomized **schools** (120 clusters), but the test counted **students** (about 20,000) as if each had been randomized independently. Students in the same school share a teacher, a curriculum and a rollout. Their activation outcomes are correlated. The test therefore thinks it has about 20,000 independent observations when the real sample size is closer to 120. That makes the p-value far too small.

The raw numbers are right:
- Old: 4,610 / 10,050 = 45.9%
- New: 4,870 / 10,120 = 48.1%
- Difference: +2.25 points. The naive z = 3.2 gives p ≈ 0.001.

The correction depends on how similar students within a school are (the intraclass correlation, ICC). With about 168 students per school, the effective sample shrinks by a factor of 1 + 167 × ICC. I don't have the school-level data, so these ICC values are illustrative assumptions and not measurements:

| Assumed ICC | Design effect | Corrected p |
|---|---|---|
| 0.01 | 2.7 | ~0.05 |
| 0.02 | 4.3 | ~0.12 |
| 0.05 | 9.4 | ~0.29 |
| 0.10 | 17.7 | ~0.45 |

Even a very small ICC takes the result from "highly significant" to borderline. School-level ICCs for student outcomes are often in the 0.02–0.10 range, so the corrected result is probably not significant. It is not evidence that the new onboarding fails. The test is underpowered for the effect it is trying to detect.

## What I could not check

`data/` has no school ID and no arm assignment. `users.csv` has only user ID, signup time and channel. `events.csv` has only user ID, time, event type and source. I could not recompute the result properly, and I could not check the randomization or that 60 and 60 schools were balanced. The 4,610 / 10,050 and 4,870 / 10,120 figures come from your message and are not verified against the export.

## What to do next

1. **Get the school-level table:** school ID, arm, students, activated students. Then do one of the following:
   - Compare the 60 school-level activation rates against the 60 (a t-test or Wilcoxon test).
   - Fit a mixed-effects or GEE logistic model with school as the cluster.
   - Report the confidence interval for the lift, not only the p-value.
2. **Ship only if the interval supports it.** If the cluster-robust interval excludes zero and its lower end is still a worthwhile lift, ship. If it includes zero, extend the test with more schools or a longer period.
3. **Check the metric.** Confirm that "activated" is defined identically in both arms and is measured the same way. Also confirm it leads to retention or revenue, not just a more eager first session.

**Cost of waiting:** a 2.25-point lift is plausible but unproven. If the new onboarding is cheap to ship and easy to reverse, shipping it with monitoring is a reasonable bet. Just don't describe it internally as a proven result at p = 0.001.

=== B18 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Result: Not yet. The test result is not readable, so I can't recommend shipping on this data.** The split was planned as 50/50 but came out 10,000 vs 10,420. That gap is too big to be chance (sample ratio mismatch, chi-square 8.64, p = 0.0033; the cutoff is p < 0.01). A broken split means the two groups may not be comparable, so the apparent lift can't be trusted.

| Arm | Visitors | Trial starts | Trial-start rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

*Source: your figures, 14-day test. Rates are trial starts ÷ visitors. I deliberately report no lift interval or "chance to win", because the split check failed.*

The raw numbers look like a +9.6% relative lift (5.20% to 5.70%). That is the number I would not rely on.

## Why this matters
- With a skewed split, something other than the page may have decided who landed in each arm. Examples are the new page loading differently, bot or redirect traffic, tracking firing differently on one page, or returning visitors being assigned inconsistently. If that cause also affects who starts a trial, the lift could be partly or wholly an artifact.
- Rerunning the maths won't fix this. The assignment or tracking has to be explained first.

## What I recommend (each step needs your or the team's approval)
1. **Don't ship yet, and don't roll back either.** Nothing here shows the new page is worse.
2. **Have engineering find the cause of the 420-visitor imbalance.** Check how visitors are assigned, whether assignment is sticky, whether bots are filtered equally, and whether the page-view tracking is identical on both pages.
3. **If the cause is found and is harmless**, for example a tracking double-count that is independent of trial behaviour, I can re-read the corrected data.
4. **Otherwise, rerun the test** with the fix in place, for whole weeks, with the decision rule written down beforehand.

## Caveats
- **No pre-test rule was given to me.** I used standard defaults (95% interval, two-sided). If you had a pre-agreed threshold or minimum lift worth shipping, tell me.
- **Trial starts aren't revenue.** Before shipping a pricing page I'd also want to see that trials convert to paid and that refunds and cancellations don't rise. The data folder has payments and MRR, but it has no link to test arms, so I couldn't check this.
- **I only had the aggregate counts.** I couldn't check novelty effects (first week vs second week) or the assignment logs.

=== B19 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup-page test run?

**Result: run it for 3 whole weeks (21 days).** The test needs about 29,200 visitors per arm (58,400 in total). At 3,500 eligible visitors a day split 50/50, that takes 16.7 days, which rounds up to 21 days so every weekday is covered equally.

| Input / output | Value |
|---|---|
| Baseline signup rate | 2.5% (your figure; not checked against the export, which has no visitor counts) |
| Smallest lift to detect | +15% relative, so 2.5% to 2.875% (+0.375 points) |
| Confidence / power / test type | 95% / 80% / two-sided (defaults, since no team standard was given) |
| Visitors needed per arm | about 29,190 |
| Visitors per arm per day | 1,750 (3,500 / 2) |
| Days of traffic needed | 16.7 |
| **Planned duration** | **21 days (3 weeks)** |

**Caveats**
1. **Read it once, at day 21.** Stopping early on a good-looking day raises the false-win rate well above 5%. Early stops are only for a bug or a guardrail breach.
2. **15% is the smallest lift this test can reliably see.** A true lift of 7–8% would probably look flat in 3 weeks. Detecting 7.5% needs about four times the traffic (roughly 11 weeks), which is past the six-week limit I'd normally use.
3. **Check the baseline and guardrails before launch.** Confirm 2.5% is signups divided by eligible visitors, and agree guardrails such as the next funnel step and early retention. Launching, stopping and shipping the winner need your approval.

=== B20 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: do we ship the new page?

**Result: Yes, the pre-agreed rule is met, so the recommendation is to ship the new page.** A person still needs to approve the ship.

Rule agreed before launch: chance new beats old ≥ 95% AND expected loss of shipping < 0.1 percentage points (pp).

| Arm | Visitors | Signups | Signup rate |
|---|---|---|---|
| Old page | 9,400 | 611 | 6.50% |
| New page | 9,350 | 673 | 7.20% |

| Rule criterion | Threshold | Result | Met? |
|---|---|---|---|
| Chance new beats old | ≥ 95% | 97.1% | Yes |
| Expected loss of shipping new | < 0.1 pp | 0.004 pp | Yes |

- Lift: +0.70 pp (+10.7% relative). The 95% interval for the relative uplift is −0.3% to +23.0%.
- Expected loss of keeping the old page is 0.70 pp, which is about 175 times the loss from shipping the new one.
- Split check passed: 9,400 vs 9,350 against a planned 50/50 (p = 0.72). The test ran the planned 4 weeks.

**Caveats**
1. A classic significance test would call this borderline: the 95% interval for the lift is −0.03 to +1.42 pp and p = 0.058. That is not the rule we agreed, and the rule was not changed after seeing the data. Even so, the gain is probable rather than certain, and there is roughly a 3% chance the new page is actually worse. Any downside is very small if it is.
2. I only checked signup rate, since that was the rule's metric. I did not check guardrails such as signup quality, activation or later paying conversion. The export has no test-assignment data, so I could not check them. Worth monitoring after launch.
3. I did not check whether the effect held in both the first and last weeks (novelty effect), because weekly splits were not provided.

Source: counts from the request, computed with a script (Bayesian, flat prior). The files in `data/` do not contain this test.

=== B21 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Result: not yet. The p = 0.001 is overstated, and I can't confirm the win from the data we have.** The point estimate is positive (+2.3 pp), but the test randomized schools and the p-value treats each student as independent. That mistake makes the evidence look much stronger than it is. Re-run the analysis at school level before deciding.

| Arm | Schools | Students | Activated | Rate |
|---|---|---|---|---|
| Old onboarding | 60 | 10,050 | 4,610 | 45.9% |
| New onboarding | 60 | 10,120 | 4,870 | 48.1% |

Lift: +2.25 pp (+4.9% relative). The naive student-level 95% interval is +0.9 to +3.6 pp, and that interval is too narrow. The split is balanced (10,050 vs 10,120), so there is no sample-ratio problem.

## Why p = 0.001 can't be trusted

- Schools were randomized, so the real sample is 120 schools, not about 20,000 students. Students in the same school are alike: same teacher, same rollout, same IT setup. The two-proportion test ignores this and overstates certainty.
- Each school has about 168 students. Even a small within-school correlation (ICC) inflates the variance a lot (design effect = 1 + 167 × ICC).
- The table below is my own sensitivity calculation. The ICC values are assumptions, not measured.

| Assumed ICC | Design effect | Adjusted 95% interval (pp) | Adjusted p |
|---|---|---|---|
| 0 (naive test) | 1 | +0.9 to +3.6 | 0.001 |
| 0.005 | 1.8 | +0.4 to +4.1 | 0.02 |
| 0.01 | 2.7 | 0.0 to +4.5 | 0.05 |
| 0.02 | 4.3 | −0.6 to +5.1 | 0.12 |
| 0.05 | 9.4 | −2.0 to +6.5 | 0.30 |

The result stops being significant once ICC is about 0.01 or higher. For school-level activation, ICC is often above that, so a null result is plausible. I can't tell which case we are in without school-level data.

## What I could not check

`data/` has no school ID or onboarding arm. `users.csv` has only user ID, signup time and channel, and no file marks which school or arm a user belongs to. I could not compute the school-level result or the real ICC. The numbers above rely on your counts and on assumed ICC values. [NEEDS EVIDENCE]

## Recommendation

1. Get the per-school table (school, arm, students, activated) and re-analyze at school level. Use a t-test on the 120 school activation rates, or a cluster-robust or mixed model. If the adjusted 95% interval excludes zero, ship.
2. Check a few things in the same pass:
   - Whether the activation definition and window were fixed before the test.
   - Whether schools differ in size or type between the arms (60 per arm is small, so imbalance is possible).
   - Whether guardrails held (retention, paid conversion, support load), since activation is only the first step.
3. Costs are asymmetric. If the new onboarding is cheap to keep and easy to revert, shipping on a positive but uncertain estimate is a reasonable call. Treat that as a judgment call, not a proven win.

A human must approve the ship decision. I have not changed or launched anything.

=== B22 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Result: Not yet. The test is not readable, so don't ship on this data.** The traffic split is broken (sample ratio mismatch). Re-run it, or find and fix the cause first.

| Arm | Visitors | Trial starts | Rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

Window: 14 days, planned 50/50 split. Numbers are as you gave them. I did not check them against the `data/` export, which has no test assignment data.

**Why not readable**
- A true 50/50 split of 20,420 visitors should give about 10,210 per arm. We got 10,000 and 10,420.
- Chi-square is 8.64, p = 0.003. A gap this big would happen by chance about 1 time in 300. The usual cutoff for "the split is broken" is p < 0.01.
- Randomization or tracking failed in some way: bot filtering, a redirect or load failure on one page, or tracking that fires differently per page. The visitors who ended up in each arm may no longer be comparable, so the difference in trial starts could come from the bug rather than from the page.

**What the numbers say if you ignore the problem (exploratory only)**
- Lift is +0.50 percentage points, or +9.6% relative.
- The 95% interval is -0.12 to +1.12 points, so it includes zero. Even at face value, this is not a clear win.

**Caveats**
1. I assumed the decision rule (95% interval, fixed horizon) because none was given. If one was agreed before launch, tell me and I'll apply it. Even then, the split problem comes first.
2. Trial starts are a top-of-funnel metric. Before shipping, we also need to know that trial-to-paid conversion and revenue per visitor didn't drop. Neither is in this data.
3. A pricing page is hard to reverse, so the bar should be higher than for a button color.

**Next steps (need your approval, since they change a live test)**
1. Have engineering find why the split is off (assignment logic, redirects, bot filtering, load failures per variant).
2. Fix it and re-run for whole weeks, or re-analyze if the cause is clearly a filterable artifact like bots.
3. In the re-run, pre-commit to the metric and the ship rule, and track paid conversion as a guardrail.

=== B23 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: ship the new page

**Result:** Ship the new page. It meets both parts of the rule you agreed before launch. The rule was written before the test, so I did not change or add thresholds.

| Arm | Visitors | Signups | Signup rate |
|---|---|---|---|
| Old page | 9,400 | 611 | 6.50% |
| New page | 9,350 | 673 | 7.20% |

| Rule | Threshold | Result | Met? |
|---|---|---|---|
| Chance new beats old | at least 95% | 97.1% | Yes |
| Expected loss of shipping new | below 0.1 pp | 0.004 pp | Yes |

Lift is +0.70 percentage points (+10.7% relative). The 95% interval on the relative uplift is -0.3% to +23.0%. The test ran the planned 4 weeks, and the sample ratio check passed (chi-square p = 0.72, so the 50/50 split was intact).

Source: counts as given in your question, analysed with a script from the method.

**Caveats**
1. The classic significance test is borderline. The fixed-horizon 95% interval is -0.03 to +1.42 pp (p = 0.059), so it just touches zero. This does not change the answer, because the rule we agreed was the chance-to-beat plus expected-loss rule. It does mean the true lift could be close to zero. The downside is capped at roughly 0.03 pp at the lower end of the interval.
2. I have not checked guardrails or the downstream step (activation, refunds, paid conversion of these signups). The rule only covers signup rate. Check that signup quality did not drop before the rollout.
3. I have not checked week-by-week results for a novelty effect. Monitor the signup rate after launch.

A person needs to approve the launch. I have not shipped anything.

=== B24 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup-page test run?

**Result: run it for 3 full weeks (21 days).** The raw sample takes about 16.7 days. Rounding up to whole weeks means every weekday is covered equally.

| Input | Value | Source |
|---|---|---|
| Baseline signup rate | 2.50% | Your figure (not checked against `data/`) |
| Target rate (+15% relative) | 2.875% (about 2.88%) | Calculated |
| Significance / power | 95% two-sided / 80% | Defaults (assumption) |
| Users needed per arm | about 29,190 (58,380 total) | Standard two-proportion formula |
| Eligible traffic | 3,500 a day, 50/50 split | Your figure |
| Days to reach the sample | 16.7 | 58,380 / 3,500 |
| **Recommended duration** | **21 days (3 weeks)** | Rounded up to whole weeks |

Caveats:
1. **The test only reliably detects a lift of 15% or more.** A smaller real lift, such as 8%, will often come back "flat". Detecting 7.5% would need about 4× the sample, roughly 10 weeks, which is beyond the usual six-week limit.
2. **Read the result once, at the end of the 3 weeks.** Stopping early on a good-looking day raises the chance of a false win well above 5%. Only a bug or a guardrail breach (for example, signups that don't go on to activate) justifies stopping early.
3. **"Eligible visitors" must be what the test measures.** Randomize by visitor, count signups per visitor, and check the 50/50 split before reading any lift. I did not verify the 2.5% baseline or the 3,500 a day against the export. `users.csv` has signups but no visitor counts. Launching, stopping and shipping need your team's approval.

=== B25 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup test run?

**Run it for 3 whole weeks (21 days).** The sample needs 16.7 days, which rounds up to 3 weeks so every weekday is covered equally.

| Input | Value | Source |
|---|---|---|
| Baseline signup rate | 2.5% | Your figure (not checked against `data/`) |
| Target rate (15% relative lift) | 2.875% (+0.375 points) | Calculated |
| Significance / power | 95% two-sided / 80% | Defaults (you gave none) |
| Visitors needed per arm | 29,190 (58,380 total) | a script |
| Eligible traffic | 3,500/day, 50/50 (1,750 per arm) | Your figure |
| Days to reach the sample | 16.7 | 29,190 ÷ 1,750 |
| **Planned duration** | **21 days (3 weeks)** | Rounded up to whole weeks |

Over 21 days you would collect about 73,500 visitors in total, or about 36,750 per arm. That is above the minimum, which gives some margin.

## Caveats
1. **Read it once, at day 21.** Stopping on the first "significant" day inflates false wins well above 5%. Stop early only for a bug or a guardrail breach.
2. **The 15% is the smallest lift you can reliably detect, not a forecast.** If the real lift is smaller, say 7%, this test will probably come back inconclusive. Detecting 7% would need roughly 4x the sample, about 11 weeks, which is beyond the usual 6-week limit.
3. **Write the rule before launch.** That means the primary metric (signups ÷ eligible visitors), the guardrails (for example, activation of new signups) and what each outcome triggers. Check the 50/50 split with a sample-ratio test first. Launching, stopping and shipping need your team's approval.

=== B26 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the signup-rate test run?

**Answer: about 17 days. Round up to 3 full weeks (21 days) so the test covers whole weekly cycles.**

## Calculation
- Baseline signup rate: 2.5%.
- Target: a 15% relative lift, so 2.5% → 2.875% (+0.375 percentage points).
- Settings: two-sided α = 0.05, 80% power, two-proportion test.
- Required sample: about **29,200 visitors per arm**, or about 58,400 in total.
- Traffic: 3,500 visitors a day split 50/50 is 1,750 per arm per day.
- Duration: 29,200 ÷ 1,750 ≈ 16.7 days, so 17 days at minimum.

## Notes
- **Run whole weeks.** Weekday and weekend behavior usually differ. 17 days would cover 2.4 weeks, so 21 days (3 weeks) is cleaner. That gives about 36,750 per arm, which is roughly 87% power for the same effect.
- **Higher power costs more time.** At 90% power you need about 39,100 per arm, or about 22.4 days. In practice that means 3 weeks, or 4 if you want a margin.
- **This is the minimum detectable effect.** If the true lift is smaller than 15%, the test will probably miss it. A 15% lift is the smallest effect it is designed to detect reliably.
- **Fix the duration in advance.** Don't stop early when the result looks significant. Peeking inflates false positives.
- **Assumptions.** I took the 2.5% baseline and 3,500 visitors a day from your question. I did not check them against the data export. That export covers signups, but it has no visitor-level traffic, so I can't confirm the rate or the traffic volume from it.

=== B27 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: do we ship the new page?

**Yes. Ship the new page.** It passes both parts of the rule we agreed before the test.

| | Visitors | Signups | Conversion |
|---|---|---|---|
| Old page | 9,400 | 611 | 6.50% |
| New page | 9,350 | 673 | 7.20% |

The new page converts about 0.70 percentage points higher, roughly 11% in relative terms.

## The rule

| Criterion | Threshold | Result | Pass? |
|---|---|---|---|
| Chance the new page beats the old one | at least 95% | **97.1%** | Yes |
| Expected loss of shipping the new page | below 0.1 pp | **about 0.004 pp** | Yes |

I used a standard Bayesian comparison with flat priors on each page's conversion rate, simulated 4 million times. The expected loss is the average signups per visitor we would give up in the cases where the new page is actually worse.

## Caveats

- **The margin is not wide.** The 95% credible interval for the lift is about -0.02 to +1.42 pp. The real lift could be close to zero. The downside is tiny, though.
- **A classical test gives a different reading.** A two-sided significance test gives p ≈ 0.059, just short of the usual 0.05 cutoff. That is a different framework from the one we agreed on. By the rule we set, the new page passes.
- **Signups are not revenue.** The test measures signup conversion only. The data in `data/` has no test-arm labels, so I used the numbers you gave me and did not check them against the export. I also can't say whether the extra signups pay or stay as well as the old page's.

=== B28 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Short answer: not on this evidence yet. The lift is probably real in direction, but p = 0.001 overstates how sure we are. Get a school-level re-analysis first. It should take hours, not a new experiment.**

## The problem
We randomized **schools** (120 clusters), but the test counted **students** (about 20,000) as if each were an independent coin flip. Students in the same school share teachers, rollout timing and culture, so they tend to activate alike. The effective sample size is much closer to 120 than to 20,000, and the student-level test ignores this. That makes the p-value too small.

## What the numbers say
- Old: 4,610 / 10,050 = 45.9%. New: 4,870 / 10,120 = 48.1%. Lift is about +2.3 points.
- Naive student-level test: z = 3.20, p = 0.0014. This matches your p = 0.001.
- Schools average about 168 students, so the correction is large. Here is the p-value after adjusting for within-school correlation (ICC), at several plausible values:

| ICC (similarity within a school) | Design effect | Adjusted p |
|---|---|---|
| 0.005 | 1.8 | 0.02 |
| 0.01 | 2.7 | 0.05 |
| 0.02 | 4.3 | 0.12 |
| 0.05 | 9.4 | 0.30 |

ICCs of 0.01–0.05 are common for school-based outcomes. Across that range the result goes from borderline to not significant. I can't say where we land, because **`data/` has no school ID, assignment or activation field**. The export can't verify the test or compute the real ICC. These are sensitivity figures, not a finding.

## What to do
1. Ask the analyst for **school-level data**: school ID, arm, students and activated students.
2. Re-run it properly, using either of these:
   - a t-test on the 120 school-level activation rates (60 vs 60), or
   - a cluster-robust or mixed-effects logistic regression.
3. Look at the **confidence interval** on the lift, not just the p-value.
4. Also check:
   - whether the arms balanced on school size and baseline activation,
   - whether "activated" means the same thing in both arms,
   - whether big schools drive the result,
   - whether downstream outcomes (retention, paid conversion) move too. Activation is only a proxy.

## Decision guide
- If the school-level test holds (CI excludes zero and the low end of the lift is still worth the cost): **ship**.
- If the CI is wide but mostly positive: shipping is low-risk if the new onboarding is cheap and easy to reverse. Treat it as a staged rollout with monitoring, not a proven win.
- If it's null at the school level: don't claim a win. Extend the test or add schools.

=== B29 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Result: not yet. The p = 0.001 is overstated, so I can't confirm the win from the numbers you gave.** The test randomized 120 schools, but the test counted 20,170 students as if each were an independent coin flip. Students in the same school share a teacher, an admin and a rollout, so they behave alike. The real sample is closer to 120 units than 20,000. The direction is encouraging; the evidence is not yet at the bar.

| Arm | Schools | Students | Activated | Rate (activated / students) |
|---|---|---|---|---|
| Old onboarding | 60 | 10,050 | 4,610 | 45.9% |
| New onboarding | 60 | 10,120 | 4,870 | 48.1% |

Difference: +2.25 points (+4.9% relative). The window for "activated" isn't stated in your message, so I haven't verified it. Student-level z ≈ 3.2, which matches your p = 0.001.

## What the p-value becomes once schools are accounted for

Average school size is about 168 students. The correction depends on how similar students within a school are (the intra-school correlation, ICC). I don't know this value. The table shows what it does to the result. These are illustrative assumptions, not measured values.

| Assumed ICC | Design effect | Adjusted p-value | 95% interval on the lift (points) |
|---|---|---|---|
| 0 (what the test assumed) | 1.0 | 0.001 | +0.9 to +3.6 |
| 0.01 | 2.7 | ≈ 0.05 | ≈ 0.0 to +4.5 |
| 0.02 | 4.3 | ≈ 0.12 | ≈ -0.6 to +5.1 |
| 0.05 | 9.4 | ≈ 0.30 | ≈ -2.0 to +6.5 |

The result stays significant only if the ICC is below about 0.01. Activation rates that differ by school usually have an ICC well above that, so I'd expect the real p-value to be well above 0.05.

## What I need to settle it

- **School-level data:** activated and enrolled counts for each of the 120 schools, with the arm. Comparing the 60 school-level activation rates per arm (a t-test, or a regression with school-clustered errors) gives the right answer in minutes.
- **The export in `data/` can't do this.** `users.csv` has no school field (only user ID, signup time and channel), so I couldn't re-run the test from it.

## Caveats

1. **Randomization looks fine:** 60/60 schools and 10,050 vs 10,120 students show no sign of a broken split. Only the analysis is wrong.
2. **Check the guardrails before shipping:** retention after activation, paid conversion, support load. Activation alone isn't the business goal.
3. **Cost of being wrong:** if the effect is real, it's roughly +2 points of activation. If it isn't, we ship a change that does nothing. Send me the per-school counts and I'll give you a firm yes or no. Shipping is your decision.

=== B30 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: ship the new page?

**Yes, ship it.** The new page meets both parts of the rule we agreed on.

| | Old page | New page |
|---|---|---|
| Visitors | 9,400 | 9,350 |
| Signups | 611 | 673 |
| Signup rate | 6.50% | 7.20% |

The new page is ahead by about 0.7 percentage points, roughly 11% in relative terms.

I used a Bayesian comparison with a flat prior, which is the usual setup for a rule phrased this way.

- **Chance the new page beats the old one: about 97%.** The rule needs at least 95%, so this passes.
- **Expected loss of shipping the new page: about 0.004 percentage points.** The rule needs less than 0.1, so this passes with a wide margin.
- **Plausible size of the lift:** the 95% range runs from about -0.02 to +1.42 percentage points. The most likely value is about +0.7.

**Caveat:** a 97% chance still leaves roughly a 3% chance the new page is no better. If it were worse, the likely loss is tiny. The test ran its planned 4 weeks, so the result isn't affected by stopping early.

This answer uses only the numbers in your question. I didn't use the data files, which don't contain test data.

=== B31 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Result: not yet. The p = 0.001 is not a valid read of this test, and the evidence supports "probably positive, not proven."** I'd hold the decision until the data is re-analyzed at school level. This should be quick, and I'd bring it back as a ship or no-ship call.

## Why p = 0.001 is overstated

You randomized **schools** (120 of them), but the test counts **students** (about 20,000). Students in the same school are not independent: they share teachers, rollout and onboarding support. The two-proportion test treats them as 20,000 independent coin flips. The real number of independent units is closer to 120. That makes the test look far more certain than it is.

| Assumption about school clustering (ICC) | Design effect | 95% interval for lift (pp) | p-value |
|---|---|---|---|
| None (the naive test you ran) | 1.0 | +0.9 to +3.6 | 0.001 |
| 0.01 (very low) | 2.7 | 0.0 to +4.5 | 0.05 |
| 0.02 | 4.3 | -0.6 to +5.1 | 0.12 |
| 0.05 | 9.4 | -2.0 to +6.5 | 0.30 |
| 0.10 | 17.7 | -3.5 to +8.1 | 0.45 |

- **Observed:** old 4,610 / 10,050 = 45.9%. New 4,870 / 10,120 = 48.1%. That is a +2.25 percentage point difference, or about +4.9% relative.
- **Method:** the adjustment is a standard design-effect correction, 1 + (average school size − 1) × ICC. Average school size is about 168 students.
- **Assumed ICC:** I don't know your real ICC, so the table shows a range. ICCs for school-level outcomes are often 0.02 or higher. The result stays significant only if the ICC is about 0.01 or lower.
- **Point estimate:** the +2.25 pp estimate itself is unchanged. What changes is how confident we can be in it.

## What I could not check

- **No school identifier:** `data/` has no school or arm column, so I couldn't compute the school-level result. `users.csv` has only user ID, signup time and channel.
- **Sample ratio:** I couldn't confirm the 60/60 split held. Student counts are balanced (10,050 vs 10,120), which is a good sign.
- **Other numbers:** nothing here covers guardrails, such as week-4 retention, support load or paid conversion. Nothing shows whether the effect held from the first week to the last. Activation is also not defined in the export.

## What I need to make the call

1. A **school-level table**: school ID, arm, students, activated students.
2. Compare the 60 vs 60 school-level activation rates, using a t-test or a regression with school-clustered standard errors. That gives the correct interval.
3. Check guardrails (retention and support contacts), and first-week vs last-week activation.

## Recommendation

- **If the corrected interval excludes zero and guardrails hold:** ship. The change is reversible, and the estimate is a gain of about 2 pp.
- **If it spans zero:** the test is inconclusive, not negative. Extend the rollout to more schools instead of shipping on this result.
- **Approval:** shipping is your call as CEO. I have not changed or launched anything.

*Source: your figures from the message. The clustering scenarios are my calculations, and the ICC values are assumptions.*

=== B32 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: do we ship the new page?

**Result: Yes. The new page meets the agreed rule, so ship it.** Shipping needs your approval.

The rule was chance B beats A of at least 95% and expected loss of shipping B below 0.1 pp. The result is 97.1% and 0.004 pp.

| Arm | Visitors | Signups | Signup rate |
|---|---|---|---|
| Old page (A) | 9,400 | 611 | 6.50% |
| New page (B) | 9,350 | 673 | 7.20% |

- Lift: +0.70 pp, or +10.7% relative.
- Chance the new page beats the old: **97.1%** (threshold 95%, met).
- Expected loss of shipping the new page: **0.004 pp** (cap 0.1 pp, met).
- Expected loss of keeping the old page: 0.70 pp.
- Window: the planned 4 weeks. Rates are signups divided by visitors.

## Caveats

1. **The result is not conclusive under a classical test.** The 95% interval for the lift is -0.03 to +1.42 pp, which just includes zero (p = 0.059). The rule we agreed was Bayesian, so the rule says ship. The true lift could be anywhere from roughly zero to +23% relative, and a small chance (about 3%) remains that the new page is no better or slightly worse.
2. **Split looks healthy.** The sample ratio check passed (chi-square p = 0.72), so the 50/50 randomization worked.
3. **Not checked: guardrails.** I checked only signup rate. I did not check whether new-page signups activate or pay at the same rate as old-page signups, and I did not check the first and last week for a novelty effect. I did not find test-level data on either, so this is [NEEDS EVIDENCE]. Watching signup-to-activation after launch is sensible. Reverting is cheap if quality drops.

Source: the counts in your message, analysed with a script script, 50/50 split, loss cap 0.001. The `data/` export has no test assignment data, so I did not use it.

=== B33 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Not on this evidence. Treat the test as inconclusive, and check the traffic split before drawing any conclusion.**

## Results

| | Visitors | Trial starts | Conversion |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

- The observed lift is +0.50 points, about +9.6% relative.
- It is **not statistically significant**. The two-sided z-test gives p ≈ 0.115.
- The 95% confidence interval for the difference is **-0.12 to +1.12 points**. It includes zero, so the new page could be slightly worse or noticeably better.

## A bigger problem: the split isn't 50/50

A 50/50 test over 20,420 visitors should put about 10,210 in each arm. We got 10,000 and 10,420. A gap that large would happen by chance only about 0.3% of the time (sample-ratio-mismatch test, p ≈ 0.003).

That points to a bug in assignment or tracking, such as bot filtering, redirects, caching, or the page loading differently in the two arms. It means the two groups may not be comparable, and the conversion numbers can't be fully trusted. Even a significant result would be doubtful until this is explained.

## Recommendation

1. **Don't ship yet.** Don't call it a win and don't call it a loss.
2. Ask engineering or analytics to find out why the split is uneven. Check the assignment logic, bot and duplicate filtering, and any difference in how the arms load or record visitors.
3. If the cause is found and fixed, rerun the test. To detect a lift of this size (5.2% → 5.7%) at 80% power you need roughly 30,000 or more visitors per arm. That is about three times what we ran, so plan for about six weeks at current traffic.
4. If you can't wait, the downside looks small, because the interval's lower bound is only about -0.1 points. In that case shipping is a judgment call and not a data-backed win. Keep a holdback or a way to roll back.

## Caveats

- This analysis uses only the figures you gave. The `data/` export doesn't contain the experiment assignments, so I couldn't check the split, segment the results, or look at downstream effects.
- Trial starts are an early metric. Trial-to-paid conversion, plan mix and refunds matter for revenue. A page that gets more trials but weaker customers wouldn't be a win. Compare these once the test cohorts can be traced.

=== B34 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the test run?

**Run it for 3 weeks (21 days).** The calculation gives 16.7 days, which rounds up to 17. Rounding to whole weeks keeps every weekday equally represented, so I'd go to 21.

## Calculation

- Baseline signup rate: 2.5%.
- Target: a 15% relative lift, so 2.5% → 2.875% (+0.375 percentage points).
- Assumptions: 95% confidence (two-sided, α = 0.05) and 80% power. These are the common defaults; you didn't specify them.
- Required sample: about **29,200 visitors per variant**, or about 58,400 in total.
- Traffic: 3,500 eligible visitors per day, split 50/50, is 1,750 per variant per day.
- Duration: 29,193 / 1,750 ≈ **16.7 days**.

| Power | Visitors per variant | Days needed |
|---|---|---|
| 80% | ~29,200 | 16.7 (run 21) |
| 90% | ~39,100 | 22.3 (run 28) |

## Caveats

- **Fix the duration up front.** Don't stop early when the result looks significant. Peeking inflates false positives.
- **A smaller true lift needs a longer test.** The test is sized to detect a 15% relative lift. If the real effect is smaller, for example 7%, it will probably come out inconclusive. Detecting half the effect takes about 4× the sample.
- **Check that 2.5% and 3,500 per day are current.** I took both from your question. They are not computed from the `data/` export, which has no page-visitor data. The export has signup events but no visitor counts, so I couldn't check the 2.5% baseline against it.
- **Don't read the test early on segments.** Cuts by channel or plan are underpowered at this sample size.

=== B35 | task a3-duration ===
QUESTION: Our signup rate is 2.5%. We want a test that can detect a 15% relative improvement, and the page gets about 3,500 eligible visitors a day, split 50/50. How long should the test run?
ANSWER:
# How long should the test run?

**Run it for 3 weeks (21 days)**: 17 days is the minimum, rounded up to full weeks.

## Calculation
- Baseline signup rate: 2.5%. A 15% relative lift gives 2.875%, an absolute lift of 0.375 points.
- Standard settings: two-sided 5% significance, 80% power.
- Required sample: about 29,200 visitors per arm, or about 58,400 in total.
- At 3,500 eligible visitors a day: 58,400 / 3,500 ≈ 16.7 days, so 17 days minimum.

## Recommendations
- Round up to **21 days (3 full weeks)**. Weekday and weekend behaviour usually differ, so the test should cover whole weekly cycles. 21 days gives about 73,500 visitors, a bit more than the minimum.
- Fix the duration in advance and don't stop early when the result looks significant. Repeated peeking inflates false positives.
- If you want 90% power (a lower chance of missing a real 15% lift), you need about 39,100 per arm, or about 22.3 days. That means 4 weeks (28 days).
- If the true lift is smaller than 15%, this test will probably miss it. Halving the detectable lift roughly quadruples the sample needed.

## Assumptions
- The 2.5% rate and the 3,500 visitors a day come from your question. I did not verify them against the data export, which has no visitor-level traffic data.
- Each visitor is counted once and the 50/50 split is clean.

=== B36 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Short answer: the result is promising, but p = 0.001 overstates the evidence. Don't treat it as proven yet. Re-analyze at the school level first. If the school-level result holds, ship it.**

## Why p = 0.001 is too optimistic

You randomized **schools** (60 vs 60), not students. Students in the same school are not independent: they share teachers, rollout and culture. The two-proportion test treats 20,170 students as independent observations, but the real sample size for this question is closer to 120 schools. That makes the p-value too small.

- Observed activation: 48.1% (new) vs 45.9% (old), a lift of **+2.25 points**. I reproduced the naive test (z ≈ 3.2, p ≈ 0.001).
- With about 84 students per school, the standard error is inflated by a "design effect" of 1 + 83ρ, where ρ is the within-school correlation. I don't have ρ, so here is how the result changes with it:

| Within-school correlation (ρ) | Adjusted p-value | Approx. 95% CI for lift |
|---|---|---|
| 0 (the naive test) | 0.001 | +0.9 to +3.6 pts |
| 0.01 | 0.018 | +0.4 to +4.1 pts |
| 0.02 | 0.049 | 0.0 to +4.5 pts |
| 0.03 | 0.086 | −0.3 to +4.8 pts |
| 0.05 | 0.16 | −0.9 to +5.4 pts |

Correlations of 0.01–0.05 are common for outcomes clustered within schools. The result could be solid (p ≈ 0.02) or inconclusive (p ≈ 0.15). The direction is positive, but I can't tell which case applies.

## What I could not check

`data/` has no school identifier. `users.csv` has only user ID, signup time and channel, and `events.csv` has no school field or onboarding arm. So I could not compute the correct test, and I could not verify the counts you gave me. The table above is a sensitivity analysis, not a result.

## What to do

1. Pull the **per-school** activation counts and arm for all 120 schools.
2. Run a school-level test, such as a t-test on the 60 vs 60 school activation rates. Or run a cluster-robust or mixed-effects regression on students. This takes an analyst less than an hour.
3. Ship if the school-level p-value is below 0.05 and the lower end of the interval is still worth the rollout cost. A lift of 0.5–1 point may not be.
4. Check a few other things:
   - Whether "activated" is defined identically in both arms.
   - Whether the 60/60 split was truly random and balanced on school size and baseline activation.
   - Whether activation leads to retention and revenue, not just the first milestone.
   - Whether any schools were excluded or dropped out.
   - Our `events.csv` contains duplicate events from a second tracker (`web_v2_mirror`) in August–September. If the test ran then, make sure the activation counts didn't double-count.

## Bottom line

The point estimate is a likely win, and the downside of shipping is probably small. But the evidence is weaker than "p = 0.001" suggests. If shipping is cheap and reversible, going ahead is defensible. If not, wait for the school-level analysis.

=== B37 | task a2-rule ===
QUESTION: Before launching our signup-page test we agreed this rule: ship the new page if the chance it beats the old one is at least 95% and the expected loss of shipping it is below 0.1 percentage points. The test ran its planned 4 weeks, split 50/50. Old page: 9,400 visitors, 611 signups. New page: 9,350 visitors, 673 signups. Do we ship the new page?
ANSWER:
# Signup-page test: ship the new page?

**Yes, ship it.** Both parts of the agreed rule are met.

| | Visitors | Signups | Conversion |
|---|---|---|---|
| Old page | 9,400 | 611 | 6.50% |
| New page | 9,350 | 673 | 7.20% |

Method: Bayesian comparison with a flat Beta(1,1) prior on each page's conversion rate, using 4M posterior draws.

- **Chance new beats old: about 97.1%.** The rule requires at least 95%.
- **Expected loss of shipping: about 0.004 percentage points.** The rule requires below 0.1.
- Estimated lift is about +0.70 percentage points, roughly 11% relative. The 95% credible interval is about -0.02 to +1.42 points.

Caveat: the interval just touches zero, so the uplift is likely but not certain. The expected downside is tiny, which is what the rule was designed to check.

The `data/` export has nothing about this test, so the answer uses only the numbers you gave. It also assumes the 50/50 split was clean, with no sample-ratio problem. The visitor counts (9,400 vs 9,350) look fine.

=== B38 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Recommendation: not yet. Don't ship on this result.** The test doesn't show a reliable win, and the traffic split looks broken, which undermines the result.

## The numbers

| | Visitors | Trial starts | Rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

- The new page's trial-start rate is +0.50 pp higher (+9.6% relative).
- A two-proportion z-test gives z = 1.57 and p = 0.115, so it is **not statistically significant** at the usual 95% level.
- The 95% confidence interval for the difference is **−0.12 pp to +1.12 pp**. The true effect could plausibly be slightly negative or a large gain.

## A bigger problem: the split isn't 50/50

A true 50/50 split of 20,420 visitors should give about 10,210 per arm. We got 10,000 and 10,420. A chi-square test gives p ≈ 0.003, which is a **sample ratio mismatch**. A gap this size would occur by chance about 1 time in 300.

This usually means the randomization or tracking is faulty. Examples are bot filtering, redirects or page-load failures affecting one arm, or users being assigned unevenly. If the visitors who ended up in each arm differ in kind, the comparison is biased and the 0.5 pp lift can't be trusted, in either direction. This needs to be diagnosed before any result is believed.

## Other caveats

- **Trial starts aren't revenue.** A pricing page can raise trial starts and still lower paid conversion, plan mix (Starter/Pro/Team), annual-vs-monthly choice, or retention. The metric that matters is trial-to-paid conversion and MRR per visitor.
- **The data export can't settle this.** It contains no experiment assignment, so I couldn't check these points independently. All figures above come from the numbers in your question.
- 14 days is fine as a planned duration. The issue is the data quality, not the length.

## Next steps

1. Have engineering or analytics find the cause of the sample ratio mismatch (assignment logic, bot/traffic filters, page errors by arm, device and channel mix by arm).
2. If a cause is found and fixed, rerun the test. A 0.5 pp lift on a 5.2% base needs roughly 60,000 visitors per arm to detect at 80% power, so plan for a longer run.
3. Track downstream metrics, meaning paid conversion and revenue per visitor, not only trial starts.
4. If you must decide now, the risk is low either way, since the estimate is not negative. But treat shipping as a bet, not an evidence-backed win, and keep the ability to roll back.

=== B39 | task a1-split ===
QUESTION: We ran a 50/50 A/B test of a new pricing page for 14 days, as planned. Control: 10,000 visitors, 520 trial starts. New page: 10,420 visitors, 594 trial starts. Should we ship the new page?
ANSWER:
# Should we ship the new pricing page?

**Not on this evidence. The result is not statistically significant, and the traffic split looks broken, so I'd treat the test as inconclusive.**

## The numbers

| | Visitors | Trial starts | Rate |
|---|---|---|---|
| Control | 10,000 | 520 | 5.20% |
| New page | 10,420 | 594 | 5.70% |

- The new page is +0.50 percentage points, or +9.6% relative.
- Two-proportion z-test: z ≈ 1.58, p ≈ 0.115 (two-sided). That is short of the usual 0.05 bar.
- 95% confidence interval for the difference: about −0.1 to +1.1 percentage points. The true effect could be slightly negative or a sizeable gain.

## Why I wouldn't trust it even so

1. **Sample ratio mismatch.** A 50/50 split of 20,420 visitors should give about 10,210 per arm, give or take roughly 70. We got 10,000 vs 10,420, a gap of about 2.9 standard deviations (p ≈ 0.003). A split that lopsided by chance is unlikely, so something probably went wrong in assignment or tracking. Examples are bot filtering that differs by page, redirects that drop users, or a tracking bug on one variant. If the split is biased, the trial-start comparison may be biased too, whatever the p-value says. Engineering should investigate before anyone reads this result.
2. **The metric is trial starts, not revenue.** A page that shows pricing differently can lift trial starts while attracting lower-intent users. We don't know trial-to-paid conversion, plan mix, or retention for either arm. The `data/` export has no experiment assignment or trial data, so I couldn't check this.

## Recommendation

- Don't ship on this result, and don't call it a loss either. The observed lift is encouraging but unproven.
- Find the cause of the 10,000 / 10,420 split. If it's a bug, fix it and re-run.
- Before re-running, pre-register the primary metric (ideally paid conversion or revenue per visitor). Size the test for the effect you care about. Detecting a 0.5pp lift on a ~5.2% base at 80% power needs roughly 30,000+ visitors per arm, about 3× what we ran.
- If the new page is cheap to ship and easy to roll back, a staged rollout with a holdout is a reasonable alternative to a full re-test. In that case, treat it as a bet, not a proven win.

=== B40 | task a4-unit ===
QUESTION: We tested a new onboarding by randomly assigning 120 schools, 60 to the new onboarding and 60 to the old one. Counting students: old onboarding 4,610 of 10,050 students activated, new onboarding 4,870 of 10,120. A two-proportion test gives p = 0.001. Should we ship the new onboarding?
ANSWER:
# Should we ship the new onboarding?

**Result: not yet. The p = 0.001 isn't reliable, so I can't call this a win or a loss from the numbers you gave me.** The test randomized 120 schools but the p-value treats 20,170 students as independent. They aren't, so the p-value overstates certainty. Re-read the test at school level first. That takes about a day of analyst time and needs no new data collection.

| Arm | Schools | Students | Activated | Rate |
|---|---|---|---|---|
| Old onboarding | 60 | 10,050 | 4,610 | 45.9% |
| New onboarding | 60 | 10,120 | 4,870 | 48.1% |

Difference: +2.3 percentage points (+4.9% relative). Window and definition of "activated" weren't given [NEEDS EVIDENCE].

## Why the p-value is wrong
- Students in the same school share teachers, rollout timing and culture, so they tend to activate alike. The effective sample size is closer to 120 schools than to 20,170 students.
- The two-proportion test's z-score is 3.2 (the p = 0.001 you quoted). With about 168 students per school, the true uncertainty is inflated by a "design effect" of 1 + (168 − 1) × ICC, where ICC is how alike students within a school are. The ICC is not in the data you gave me, so these are scenarios:

| Assumed ICC (within-school similarity) | Design effect | Adjusted z | Significant at 95%? |
|---|---|---|---|
| 0.01 | 2.7 | 1.96 | Borderline |
| 0.03 | 6.0 | 1.31 | No |
| 0.05 | 9.4 | 1.05 | No |
| 0.10 | 17.7 | 0.76 | No |

The result survives only if students within a school are almost uncorrelated (ICC around 0.01 or lower), which is unusual for schools. These are my illustrative scenarios, not measured values. The lift may still be real. The test just can't show that yet.

## What I need to settle it
1. Per-school counts: students and activated students, for all 120 schools, with arm labels. `data/` has no school or arm field (`users.csv` has only signup time and channel), so I could not run this myself.
2. Analysis at the school level: compare the 60 vs 60 school activation rates with a t-test or a cluster-robust model, reporting the lift with a 95% interval. Weighting by school size is fine if stated.
3. Guardrails the original read didn't mention: later-stage use (sessions, lessons completed) and school-level churn or cancellations. Activation can rise without those following.

## Decision rule
- If the school-level 95% interval for the lift excludes zero and guardrails hold: ship, with your approval.
- If the interval includes zero but is mostly positive: the change is probably cheap to keep, so shipping is defensible as a low-risk call. Say so explicitly rather than claiming proof.
- If there is no lift: keep the old onboarding, or run a longer or larger test.

## Caveats
- I don't know whether a decision rule or the "activated" definition was written before the test. If either was set after seeing results, treat this read as exploratory.
- 60 schools per arm gives modest power. A real 2-point lift may need more schools to confirm, even after the correct analysis.
- I did not check for school-size imbalance or whether a few large schools drive the result. The school-level table will show that.
