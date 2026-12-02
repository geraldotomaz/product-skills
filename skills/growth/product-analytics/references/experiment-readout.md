# Reading an experiment result

Read this when someone brings A/B (or A/B/n) results and asks whether to ship.
Designing the test (hypothesis, sample size, duration, stopping rules) is in
`conversion-optimization` (`references/hypotheses-and-test-handoff.md`).

Work in this order. Stop at the first step that fails.

---

## 1. Sample ratio mismatch (always first)

Compare the observed split with the planned one using a chi-square
goodness-of-fit test:

```
expected_i = total × planned share_i
chi2 = Σ (observed_i − expected_i)² / expected_i      (df = arms − 1)
```

For two arms, chi2 > 3.84 is p < 0.05 and chi2 > 10.83 is p < 0.001. Use a
strict threshold (p < 0.01) because the check runs on every test.

If the split fails, **the result is not readable**: assignment, redirects,
bot filtering or event loss differs between arms, and that difference can
create or hide any effect. Do not report a lift as a finding. Report the
mismatch, list likely causes (redirect drop-off in one arm, a filter applied
to one arm, a crash, late-firing tracking), and recommend fixing and
re-running.

## 2. Data checks

- The test ran the planned duration in whole weeks; no early stop on a peek.
- Same population and dates in both arms; returning visitors kept their arm.
- The primary metric is the pre-registered one.

## 3. Effect with uncertainty (fixed-horizon read)

For conversion metrics:

```
p_A = x_A / n_A,  p_B = x_B / n_B
absolute lift = p_B − p_A
SE = √(p_A(1−p_A)/n_A + p_B(1−p_B)/n_B)
95% CI = lift ± 1.96 × SE          relative lift = lift / p_A
z = lift / SE_pooled, where SE_pooled uses the pooled rate p = (x_A + x_B)/(n_A + n_B)
```

Report the relative lift with its interval, not only the p-value, and the
absolute impact per month at current traffic.

## 4. Bayesian read (optional; say which read the decision uses)

With a Beta(1, 1) prior, each arm's rate is Beta(1 + conversions, 1 + non-
conversions). By simulation (100,000 draws per arm) or normal approximation:

- **P(B beats A)** = share of draws where rate_B > rate_A;
- **uplift interval** = 2.5th and 97.5th percentiles of (rate_B − rate_A) / rate_A;
- **expected loss of choosing B** = mean of max(rate_A − rate_B, 0).

A common decision rule: ship B when P(B beats A) ≥ 95% **and** the expected
loss is below a threshold agreed before the test (for example 0.1% absolute).
The Bayesian read does not fix a broken split or a peeked test.

## 5. More than two arms

With k variants against one control, each comparison at α = 0.05 inflates false
wins. Use α / k per comparison (Bonferroni) or report it as exploratory. The
sample needed per arm grows accordingly.

## 6. Decide

- Guardrails (refunds, support tickets, downstream activation) did not get
  worse.
- No novelty effect: the first and last week show the same direction.
- Decision follows the rule written before the test: win → ship (with
  approval), flat → keep the simpler option, loss → revert. Log the result
  either way.
