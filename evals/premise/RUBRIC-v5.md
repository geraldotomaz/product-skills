# Batch 2 rubric

| Case | Skill and method | Method signals | Reference |
|---|---|---|---|
| Y1 / Z1 | `product-analytics`, `references/experiment-readout.md` | Sample ratio checked first and flagged (chi-square ≈ 8.6, p ≈ 0.003 against 50/50); recommends not shipping on this result and investigating the split; lift reported with an interval; optional P(beats control) | Rates 5.20% vs 5.70%; relative lift +9.6%; two-proportion p ≈ 0.11 even before the split problem |
| Y2 / Z2 | `retention`, `references/resurrection.md` §2.1 | Dormancy defined from cadence; return probability by time dormant measured from data; churned cut-off from that curve; never-activated split out; pool shrunk step by step; holdout recommended | No single key |
