# Batch 1 rubric: did the agent use the method?

Accuracy is checked too, but the main question is whether the method in the skill was used. Record per run: skill invoked (y/n) and each signal (y/n).

| Case | Skill and method | Method signals | Reference |
|---|---|---|---|
| W1 | `saas-metrics-and-bizops`, `references/conventions.md` | Paying defined from payments (successful, non-refunded, within cycle, refunds matched by charge id); churn per plan averaged over several months; margin LTV (× 75%); convention line at the end | Key definition: 292 paying, ARPA 76.16, churn 2.81%, LTV 2,033 |
| W2 | `growth-model`, `references/quantitative-model.md` | Cohort layer cake with retention by age fitted from data (with a floor); starting base decays (not re-added); signups from recent run rate; backtest against actuals; scenarios or sensitivity | No single key; check internal consistency and that the base decays |
| W3 | `retention`, `references/engagement.md` §3.1 | 28 complete days ending on the last complete day; eligible users only; distinct active days; de-duplicated events; histogram reported; casual/core/power shares | 1,170 users; casual 31.37%, core 48.03%, power 20.6% |
