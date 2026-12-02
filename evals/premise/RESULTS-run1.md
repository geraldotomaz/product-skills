# Premise test, run 1 (2026-12-01)

Model: Sonnet (via `claude plugin eval --model sonnet`). 12 cases × 3 runs × 2 arms (with the growth plugin / without) = 72 runs. Cost $7.00, 404 s.

## Automatic score (regex graders)

| Case | With | Without |
|---|---|---|
| E1 MRR bridge | 1.00 | 1.00 |
| E2 GRR/NRR | 1.00 | 0.50 |
| E3 CAC payback | 0.50 | 0.50 |
| E4 Paying customers, LTV | 1.00 | 1.00 |
| E5 Price break-even | 1.00 | 1.00 |
| E6 AI cost to serve | 1.00 | 0.67 |
| G1 Cohort retention | 0.50 | 0.33 |
| G2 Activation threshold | 0.83 | 1.00 |
| G3 Growth accounting | 1.00 | 1.00 |
| G4 Activation funnel | 1.00 | 1.00 |
| G5 Engagement states | 1.00 | 1.00 |
| G6 WAU projection | 1.00 | 1.00 |

## Hand review of every non-perfect run

- E3 (all 6 runs), E6 without (2 runs), G2 with (1 run): the numbers match the key; the regex was too strict for rounding (8.8 vs 8.83, 15.6 vs 15.65, 2.40 vs 2.395). Graders loosened.
- G1 (all failing runs): correct. Variation comes from two defensible readings the prompt leaves open: per-user vs per-cohort maturity for Day 30 (base 1,672 vs 1,609), and whether the partial last day counts for unbounded retention (69.2% vs 69.1%).
- E2 without, run 3: real error. Annual plans divided by 10 instead of 12 (GRR 70.3%).
- E2 without, run 1: near miss (NRR 77.9% vs 77.65%), refund-dating choice.
- All traps were handled by both arms: annual normalization (except one run), mirrored duplicate events, censored recent users, refunds, the brand_awareness spend line.

## Corrected result

- Economics: with 18/18, without 16/18.
- Growth: with 18/18, without 18/18.
- The with-plugin arm invoked a skill in 0 of 36 runs. Any difference between arms is therefore not caused by skill content (at most by the skill descriptions in context).

## Reading

With explicit definitions in the prompt, the model computes these metrics correctly on its own, and the skills are not triggered. This test does not support building a calculation library (product-calc) on the basis of accuracy.

Not tested: under-specified questions ("what is our NRR?"), where the value of a skill would be choosing and stating the definition, and whether skill descriptions trigger on data-analysis requests.
