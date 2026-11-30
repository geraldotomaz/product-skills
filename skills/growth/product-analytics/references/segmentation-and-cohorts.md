# Segmentation, cohorts, relationships and diagnosis

Fictional numbers from Acme Learning throughout.

## 1. Segmentation

State four things for every segmentation:

| Variable | Example |
|---|---|
| Population | New learners on any plan, excluding staff and test accounts |
| Starting point | Signed up between 1 and 30 September |
| Behavior measured | Completed ≥1 lesson |
| Period | Days 1–28 after each learner's signup |

You are looking for lines that are **distinct and move predictably**. If the
lines overlap, segment differently; ten attempts is normal.

Progression: **basic** (who they are: device, channel, country, plan) →
**behavioral** (what they did: feature used, X actions in Y days, combinations)
→ **cohort** (when they arrived).

What to do with a good segmentation: make the weak segment behave more like the
strong one, acquire more of the strong one, or build a separate experience for each.

Two traps:
- **Self-confirming company segments.** Payer versus non-payer retention mostly
  proves that people who stay are the people who pay.
- **Too many layers.** Five nested filters find spurious patterns. Ask "what
  would I do with this?" for every extra layer.

## 2. Cohort tables and heatmaps

A retention cohort table shows whether value lasts; reading curves is covered in
`saas-metrics-and-bizops`. A behavioral heatmap (cohort rows × weeks since start,
coloured by an engagement measure) adds the depth of engagement and early
warnings. Four patterns:

| Pattern | Meaning | Fictional example |
|---|---|---|
| Vertical band | Something happens at the same point of everyone's journey | Week-2 dip when the free trial ends |
| Horizontal band | One cohort arrived better or worse | September cohort from a broad discount campaign engages less |
| Diagonal band | Something hit everyone on the same calendar date | An outage on 14 October shows up at a different week index per cohort |
| Isolated block | An experiment or campaign touched specific cohorts | A new onboarding test on two weekly cohorts |

Rules: use windows relative to each user's start; blank cells whose window has
not elapsed; compare against your own previous cohorts before external benchmarks.

## 3. Activation funnel

Four steps: **first interaction → setup → aha moment → habit**.

1. Define candidate events for each step.
2. For each candidate, measure how strongly doing it (within N days) relates to
   the next step and to long-term retention.
3. Pick the candidate with the strongest relationship that a meaningful share of
   users reach and that the product can influence.
4. If a candidate has almost no variance (everyone does it), it cannot
   discriminate and is not a useful step.

Fictional result: "completed first lesson in 3 days" (62% reach it, strong
relationship with week-4 activity) beats "filled in profile" (95% reach it, weak
relationship). Read funnels by cohort, not as a snapshot.

## 4. Relationship between variables

| Outcome | Measure | Say it as |
|---|---|---|
| Continuous (minutes, lessons) | Correlation | "moderate positive relationship (r = 0.42)" |
| Binary, common | Risk ratio | "2.1× as likely to be active in week 8" |
| Binary, rare or universe uncertain | Odds ratio | "odds 3× higher" |

Working thresholds (adjust to your context): treat a risk ratio of about 2× or
more as a candidate activation action, and an odds ratio above 2 as worth
exploring. Require at least 30 observations per group for any rate, and report
a confidence interval. A ratio below 1 means adopters do worse.

Watch for **circular markers**: an "achievement earned" flag that the system
sets automatically on every action is a mirror of activity, so its lift is
meaningless. Use voluntary actions.

Correlation is not causation. Use a randomized test, a staggered rollout or a
natural experiment to establish cause.

## 5. Process behavior chart (XmR)

Every metric wobbles. An XmR chart tells you which wobbles deserve attention.

1. Take 15–25 recent points (days or weeks), excluding the incomplete period.
2. Mean of X = average of the points.
3. Moving range (mR) = absolute difference between consecutive points; average them.
4. Natural process limits = mean ± 2.66 × average mR.
5. Signals:
   - one point outside the limits (strong signal: investigate),
   - three of four consecutive points closer to one limit than to the mean (moderate),
   - eight consecutive points on the same side of the mean (a shift).

If the metric is unpredictable (frequent signals), hunt the special cause of each
one. If it is predictable but too low, the system needs to change; tweaking at
the edges will not move it out of its band. Comparing yesterday with the day
before is the classic way to mistake noise for a drop.

## 6. Diagnosis worksheet (for "why did X change?")

```
Metric and definition:
Change observed:            (value before, value after, dates, size)
Expected variation:         (XmR limits or same-period-last-cycle range)

1. Real?        freshness ✓/✗  tracking change ✓/✗  definition change ✓/✗  second source ✓/✗
2. Formula:     numerator Δ ___   denominator Δ ___
3. Mix:         segment shares before/after ___   rate per segment before/after ___
4. Location:    platform ___ channel ___ country ___ plan ___ new/returning ___ funnel step ___
5. Timing:      releases ___ experiments ___ campaigns ___ pricing ___ incidents ___ holidays ___
6. External:    seasonality ___ competitor ___ platform/policy ___
Hypotheses:     H1 ___ (status)   H2 ___ (status)   H3 ___ (status)
Explanation:    ___  (covers __% of the change)
Confidence:     high / medium / low, because ___
Next step:      ___
```

Fictional walk-through: weekly paid conversions fell 18%. Load complete,
tracking unchanged. Numerator fell, denominator (checkout starters) rose 12%.
Mix: a partner campaign sent many low-intent visitors; conversion for organic
starters is flat, for partner starters it is a third of organic. Timing matches
the campaign launch. Conclusion: a mix shift, not a checkout problem. Confidence
high, because organic conversion is flat in both sources.

## 7. Confounders to plan for

Day of week, public holidays, campaigns and promotional sends, pricing or offer
changes, releases, billing batch runs and outages, data migrations, and cohort
maturity. Compare like with like (same weekday, same stage of the month) and
write which confounders you controlled.
