# Method gaps in the public skills

Quantitative methods that are standard in growth and monetization practice but missing or only named (without formula and decision rule) in the current skills. Backlog for stage S1, to be written in our own words with fictional examples. Order within each skill = expected value to users.

**Lesson from the method tests (2026-12-02, `evals/premise/RESULTS-run3.md`, `RESULTS-run4.md`):** a method changes agent behavior only when its decision rule is in the SKILL.md body and the skill fires. Put the rule and default convention in the body; keep formulas and examples in `references/`.

Also done 2026-12-02: SaaS metric conventions (paying now, margin LTV, payback, NRR/GRR) in `saas-metrics-and-bizops`; cohort layer-cake model in `growth-model`; natural-frequency histogram in `retention` (engagement). Batch 2: experiment readout (SRM, intervals, Bayesian read, Bonferroni) in `product-analytics`; return probability by time dormant in `retention` (resurrection). Results: `evals/premise/RESULTS-run5.md`, `RESULTS-run6.md`.

| Skill | Add | Status today |
|---|---|---|
| `retention` (`references/activation.md`) | Threshold sweep with risk ratio / odds ratio and 95% CI; "Venn" overlap score; cohort-level activation regression (R²); age eligibility rule | **Done 2026-12-02** (threshold sweep, RR/OR with CI, phi rule, eligibility, candidate unit); Venn score and regression still open |
| `retention` (`activation.md`) | Define moments backwards (habit → aha → setup), each with a plain-language statement and an "X in Y" metric; aha with a quality filter; prune rules (low correlation, small samples); activation survival by segment with step-drop reading rules | Partial |
| `retention` (`resurrection`) | Voluntary vs involuntary dormancy; churn = dormant beyond N periods; resurrection probability by time dormant; recovering never-activated users as a separate flow | Partial |
| `retention` (`churn-diagnosis.md`, `engagement.md`) | Five cohort views (absolute, %, relative change, vs average) and heatmap patterns; engagement LTV per cohort; natural-frequency histogram procedure | **Done 2026-12-09:** five views, cumulative base and heatmap reading in `churn-diagnosis.md`; engagement LTV per cohort still open |
| `growth-model` (`references/quantitative-model.md`, new) | Weekly bottom-up model: loops fed by last period's actives and content stock, retention by cohort age, key-action maturation by cohort age, engagement-state mix; decay of the starting base; scenario and sensitivity | Absent |
| `growth-model` (`references/acquisition-loops.md`) | Growth multiplier 1/(1−V) and horizon-adjusted version; viral k = i × c read by cohort; ROAS by cohort; word-of-mouth coefficient with regression check; layer-cake projection model | **Done 2026-12-09:** k per cycle with cycle time, multiplier 1/(1−k), cohort reading in `acquisition-loops.md`; ROAS by cohort and word-of-mouth regression still open |
| `growth-model` | One prioritization convention | **Done 2026-12-07:** ICE replaced by impact × confidence ÷ effort (1–5 each, scales in `conversion-optimization`), used across the repo |
| `conversion-optimization` | Bayesian Beta-Binomial read (P(beats control), uplift interval, expected-loss stopping rule); A/B/n sample multiplier and Bonferroni; triggered analysis; per-field form friction metrics; weighted scorecard | Frequentist basics only |
| `monetization-strategy` (`references/pricing-research.md`) | Van Westendorp intersections; conjoint sample size, fit and marginal willingness to pay; paywall exposure rate; free-vs-paid value diagnosis rules | **Done 2026-12-09:** intersection convention, sample rule and limits in `pricing-research.md`; conjoint and paywall metrics still open |
| `pricing` (`references/pricing-math.md`) | Time-to-convert distribution with Kaplan–Meier for discount triggers | Absent |
| `product-analytics` | NPS; Kaplan–Meier time-to-event; trial conversion traced by first paid charge; flow vs stock for plan mix; entitlement MRR vs collected cash; bounded estimates when only a proxy exists | Partial |
| `saas-metrics-and-bizops` | "Paying now" = last paid charge within cycle + grace; calibrate a loop model against actuals before projecting; state the payback and LTV convention used | Formulas present, conventions implicit |
| `product-strategy` | Product-market-fit survey threshold with segment recompute; monetization ladder (order-of-magnitude ARPPU steps) as a strategy dimension | Absent |
| `product-leadership` | Decision budget (impact × reversibility), decision circles, decision journal with process-vs-luck review (also the seed of the product ledger `decision` record) | Partial |
| `saas-metrics-and-bizops` | Driver trees (revenue, new, active users) and shortlisting KPIs by correlation with the outcome | Absent |

Formulas and worked examples go into `references/`; the decision rule and default convention go in the `SKILL.md` body (see the lesson above). This keeps each `SKILL.md` short, since evidence suggests long skills can hurt agent performance. Each addition is also a candidate definition for `DEFINITIONS.md` and, if `product-calc` is built, a tested function.
