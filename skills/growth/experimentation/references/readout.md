# Reading a test

Work in this order. Stop at the first step that fails.
`scripts/ab_test.py read` computes steps 1, 3 and 4 from counts.

## 1. Sample ratio mismatch (always first)

```
expected_i = total × planned share_i
chi2 = Σ (observed_i − expected_i)² / expected_i      (df = arms − 1)
```

For two arms, chi2 > 6.63 is p < 0.01. Use p < 0.01 because the check runs on
every test.

If it fails, **the result is not readable**: assignment, redirects, bot
filtering or event loss differs between arms, and that can create or hide any
effect. Report the mismatch and the likely cause (a redirect that loses users
in one arm, a filter applied to one arm, a crash, late-firing tracking).
Recommend fixing and re-running.

## 2. Data checks

- Ran the planned duration in whole weeks; no stop on a peek.
- Same population and dates in both arms; returning units kept their arm.
- The primary metric is the one in the brief.
- Counts are at the unit of randomization (see `design.md` §1).
- The bot filter written in the brief was applied the same way to both arms,
  and it uses nothing the variant can change.

## 3. Effect with uncertainty (fixed horizon)

```
p_A = x_A / n_A,  p_B = x_B / n_B
absolute lift = p_B − p_A                      relative lift = (p_B − p_A) / p_A
SE = √(p_A(1 − p_A)/n_A + p_B(1 − p_B)/n_B)
95% interval of the absolute lift = lift ± 1.96 × SE
z test = lift / SE_pooled, with p = (x_A + x_B)/(n_A + n_B) and
SE_pooled = √(p(1 − p)(1/n_A + 1/n_B))
```

Report the relative lift with its interval and the impact per month at current
traffic. A p-value alone is not a readout.

Fictional example (Acme Learning, pricing page, 4 weeks, 50/50):
A 12,000 visitors, 480 signups (4.00%); B 12,050 visitors, 540 signups (4.48%).
Split check passes (chi2 ≈ 0.10). Absolute lift +0.48 pp (+12% relative), 95%
interval about −0.03 to +0.99 pp, p ≈ 0.06, so the fixed-horizon rule says
**not significant**: the interval includes zero. With 12,000 per arm the test
could reliably detect only about an 18% relative lift, so "not significant"
here means "not enough data", not "no effect".

## 4. Bayesian read

Prior Beta(1, 1). Each arm's rate is Beta(1 + conversions, 1 + non-conversions).
By simulation (100,000 draws per arm):

- **chance B beats A** = share of draws where rate_B > rate_A;
- **relative uplift interval** = 2.5th and 97.5th percentiles of
  (rate_B − rate_A) / rate_A;
- **expected loss of shipping B** = mean of max(rate_A − rate_B, 0), and the
  same for A.

The usual rule: ship B when the chance it beats A reaches the agreed level
**and** its expected loss is below the agreed cap. Expected loss is in the
metric's units (here, percentage points of conversion), so the cap must be
agreed in those units before the test.

Same example: chance B beats A ≈ 97%, expected loss of shipping B ≈ 0.003 pp.
Under a rule of "≥ 95% and loss < 0.1 pp" B ships; under the fixed-horizon rule
it does not. Both reads are correct; **the rule written before the test
decides**. If none was written, report both and say the call is a judgment.

The Bayesian read does not repair a broken split, a wrong unit or a test whose
metric changed after launch.

## 5. Looking early

- Stopping a fixed-horizon test the first day it looks significant inflates
  false wins well above the nominal 5%. Read it once, at the planned end.
- If the team wants interim looks, decide them before launch:
  - **group sequential:** a few planned looks with a stricter threshold early
    (for example, require p < 0.001 at the halfway look and p < 0.05 at the
    end); a statistics library or the experimentation platform computes exact
    boundaries;
  - **Bayesian with an expected-loss cap:** acceptable to check often, because
    the decision stops only when shipping the leader costs little if wrong.
    It still needs a maximum duration and whole weeks.
- **Days left** under a fixed horizon: (n per arm still needed × arms) / daily
  eligible units, rounded up to the week boundary from the start date.

## 6. More than two arms

With k variants against one control, use α / k per comparison (Bonferroni), or
label the read exploratory. Under a Bayesian rule, compute the chance each arm
is the best among all arms, not only against control.

## 7. Revenue and other continuous metrics

- Compare means per randomized unit, including the units with zero.
- Welch's interval: diff ± 1.96 × √(s_A²/n_A + s_B²/n_B).
- Cap outliers at a percentile fixed before the test; report capped and uncapped.
- Revenue per visitor = conversion × average order value. Report both parts so
  a lift from fewer, larger orders is visible.
- A conversion lift with lower revenue per visitor is not a win if revenue was
  the primary metric.

## 8. Decide

- Guardrails did not get worse; the downstream step held.
- First and last week point the same way (no novelty or learning effect).
- Decision follows the rule: win → ship (with approval), flat → keep the simpler
  option, loss → revert. Log it (`design.md` §6).
