# Designing a test

Read this before launch: sizing, duration, the brief, QA and the results log.
Readout formulas are in `readout.md`.

## 1. Unit of randomization

Randomize the smallest unit that cannot contaminate the others, and analyse at
that same unit.

| Change | Randomize by | Why |
|---|---|---|
| Landing page, signup form | Visitor (cookie or device) | No shared state between visitors |
| In-app feature, onboarding | User account | The same person returns on several devices |
| Team plan, shared workspace, classroom | Account, team or school | Members see each other's experience |
| Price shown | Account, held for the whole test | A person who sees two prices distrusts both |

If the unit is larger than what you count (accounts randomized, visitors
counted), the data has fewer independent units than rows. Aggregate to the
unit before reading, or the interval will be too narrow.

**Non-human traffic.** Bots, crawlers, uptime checks and link previews often
get assigned to an arm like any visitor. They convert at zero, so they dilute
the baseline (the test looks underpowered and takes longer), and if they hit
one arm more than the other they fail the sample ratio check. Before launch:

- Size the test on the human baseline: conversions over human units only.
- Write the filter into the brief (known bot lists, user-agent and network
  rules, no script execution) and apply it the same way to both arms.
- The filter must not depend on anything the variant can change. "Scrolled
  the page" or "clicked the CTA" are outcomes; filtering on them removes
  different people from each arm and biases the result.
- Metrics further down the funnel (started checkout, tried to pay) are
  already human and need no filter.
- Keep the visitor as the unit when you can. Randomize by session only if the
  visitor id is unreliable, and say what that costs: a returning person can
  see both arms, and one person's sessions are not independent, so the
  interval is too narrow and the effect is diluted.

## 2. Sample size

Two arms, a conversion rate, two-sided test:

```
p1 = baseline rate,  p2 = p1 × (1 + MDE_relative)
n per arm = (z_α/2 + z_β)² × (p1(1 − p1) + p2(1 − p2)) / (p2 − p1)²
```

With α = 0.05 and power 80%, (z_α/2 + z_β)² = (1.96 + 0.84)² ≈ 7.85.

Fictional example (Acme Learning): signup rate 4%, smallest lift worth shipping
10% relative, so p2 = 4.4%:

```
n = 7.85 × (0.04 × 0.96 + 0.044 × 0.956) / 0.004² ≈ 39,500 per arm
```

For k variants against one control, use α / k in z_α/2 (Bonferroni): more arms
need more users per arm.

For a continuous metric (revenue per visitor, minutes learned):

```
n per arm = 2 × (z_α/2 + z_β)² × σ² / δ²
```

where σ is the standard deviation per unit from recent history and δ the
smallest difference in means worth shipping. Heavy tails make σ large: cap the
metric at a percentile (for example the 99th) chosen before the test, and size
with the capped σ.

## 3. Duration

```
days = (n per arm × arms) / eligible units per day
```

Round **up to whole weeks**. Acme Learning, 3,000 eligible visitors a day, two
arms: 79,000 / 3,000 ≈ 26.3 days, so 4 weeks.

If it runs past about six weeks: test a bolder change, move to a higher-traffic
step, or use a proxy metric only where it is shown to predict the real one.
Long tests also lose users to cookie resets and collide with other launches.

## 4. Test brief

```
Test name:                      Owner:                 Approver (human):
Hypothesis:                     (from the backlog in conversion-optimization or growth-model)
Variant(s) and control:         (what changes; screenshots or mockups)
Unit of randomization:          (visitor / user / account / team)  Unit of analysis: (same)
Audience and exclusions:        (device, source, new vs returning; staff, bots, existing customers)
Bot filter:                     (rule, applied to both arms, uses nothing the variant changes)
Allocation:                     (e.g. 50/50)
Primary metric:                 (numerator, denominator, window, unit)
Guardrails:                     (must not get worse)
Baseline, MDE, sample per arm:  Duration (whole weeks) and end date:
Decision rule:                  (fixed horizon at 95%, or Bayesian: chance to beat ≥ x% and expected loss < y)
Early stop only for:            guardrail breach, bug, sample ratio mismatch
Interactions:                   (other tests or campaigns on the same audience)
Outcomes:                       win → ship (approval); flat → simpler option; loss → revert; log all
```

A person approves the brief before launch.

## 5. Pre-launch QA

- [ ] Both arms render on every device and browser in the audience.
- [ ] The primary metric's events fire in both arms (check in a staging run).
- [ ] Assignment is sticky: the same unit sees the same arm on return.
- [ ] Exclusions applied equally to both arms.
- [ ] An A/A run, or the first day, shows the planned split.

## 6. Results log

One row per test, kept where the team can search it:

```
| Test | Dates | Unit | Primary metric | Result (win / flat / loss / not readable) | Lift (95% interval) | Decision | What we learned |
```

Flat and lost tests are the most useful rows: they stop the same idea being
tested again.
