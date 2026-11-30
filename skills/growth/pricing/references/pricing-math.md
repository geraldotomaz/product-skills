# Pricing math, with a fictional example

All numbers below are invented for **Acme Learning**, a fictional self-serve SaaS for tutors.

## Breakeven conversion change

For a price change of `p` (as a fraction), revenue stays flat when conversion changes by `-p / (1 + p)`.

| Price change | Conversion can fall by up to |
|---|---|
| +10% | −9.1% |
| +20% | −16.7% |
| +30% | −23.1% |
| −10% | must rise by +11.1% |

Use this to decide whether a test result is good enough. It ignores churn and mix effects; the cohort model below includes them.

## Cohort value

```
12-month value = paid customers × ARPU × Σ retention(m), m = 1..12
```

Acme today: 1,000 trials per month, 18% trial→paid, $20/month, retention curve summing to 8.4 paid months over 12.

- Current: 180 × $20 × 8.4 = **$30,240** per monthly cohort.
- Proposed $24 (+20%) with 15.5% trial→paid (−14%) and retention summing to 8.1 (a slightly worse early month): 155 × $24 × 8.1 = **$30,132**. Roughly flat: the price rise is eaten by conversion and churn. The decision depends on gross margin and on the pessimistic case.
- Gross margin 78% → 72% after AI cost per user on the higher tier? Then gross profit falls. **Recommendation:** test $22 with the AI feature gated to the top tier instead.

## Value-based anchor

Tutors save about 3 hours a week on lesson prep. At a $25/hour value of time, that is about $300 a month of differentiated value. The next-best alternative (templates plus a generic chatbot) costs about $20 a month and saves about 1 hour.

```
differentiated value ≈ (3 − 1) h × 4.3 weeks × $25 ≈ $215 / month
capture 10–15%        ≈ $21–$32 / month
floor (cost to serve at 90th percentile, 75% gross margin) ≈ $14 / month
```

So the range is $21–$32 with a $14 floor, and the test should run at $24 against $29.

## Annual discount check

At 17% off ($199/year versus $240), annual customers renew at 70% against a 12-month monthly survival of about 45%. Cash arrives up front, and expected 24-month revenue per annual customer is higher. Keep the discount and test 20% only if annual uptake is below about 25% of new paid customers.
