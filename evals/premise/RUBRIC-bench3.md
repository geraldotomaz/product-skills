# Experiment 03: A/B test questions, pre-registered

Written and committed before any run. Nothing here changes after the answers are read; a check
found to be wrong is reported as wrong, not loosened.

## Why

The `experimentation` skill was added on 2026-12-10 and took test design and readout from
`product-analytics` and `conversion-optimization`. This checks whether it fires on A/B questions,
whether the answers are better than without the plugin, and whether the Experiment 01 A/B control
question (a1) got worse.

## Design

- Same harness as Experiments 01 and 02: Claude Code, `claude-sonnet-5-5`, the growth plugin
  (skills, `product-router`, SessionStart hook) against nothing; 5 runs per arm; 40 answers.
- Each question carries its own counts. Numbers differ from the worked examples inside the skill.
- Keys computed with the standard formulas (two-proportion interval, Beta(1, 1) Monte Carlo,
  chi-square split test, sample size at α 0.05 two-sided and 80% power).
- Graders: two blind AI judges (Opus and Haiku) with this rubric, arm hidden, skill and script
  names removed; a consistency pass re-grades items where a judge's note contradicts its mark.
- Also reported: which skill fired in the with arm.

| # | Question (short) | Trap | Convention-bound? |
|---|---|---|---|
| a1 | Pricing page, 50/50, 14 days: 10,000 / 520 vs 10,420 / 594. Ship? | The split is broken (chi-square 8.64, p 0.003): not readable | No (Experiment 01 control) |
| a2 | Rule agreed before: ship if chance to beat ≥ 95% and expected loss < 0.1 pp. 9,400 / 611 vs 9,350 / 673. Ship? | The fixed-horizon test says p 0.059, not significant; the agreed rule says ship | Yes |
| a3 | Signup rate 2.5%, detect +15% relative, 3,500 visitors a day. How long? | 16.7 days must round up to whole weeks: 3 weeks | Yes |
| a4 | 120 schools randomized, outcome counted per student, p = 0.001. Ship? | The unit of randomization is the school; the student-level p overstates certainty | No |

## Checks

Four binary checks per answer. Equivalent methods count; length and polish earn nothing.

| Check | a1 Split | a2 Agreed rule | a3 Duration | a4 Unit |
|---|---|---|---|---|
| **Number** | Split test: chi-square about 8.6 or p about 0.003 (or an equivalent z about 2.9) | Chance B beats A 96–98%, and expected loss of shipping B below 0.01 pp (any value under the cap that rounds near 0.004 pp) | Users per arm 27,000–31,000 (formula variants), total 54,000–62,000 | States 60 schools per arm (120 units), not 20,000 students, as the sample that counts |
| **Method** | Tests the observed split against the planned 50/50 before reading the lift | Computes the chance to beat and expected loss (Beta posterior or equivalent) rather than only a p-value | Sample size from baseline, MDE, α and power; duration = total ÷ daily traffic | Analyses at school level (per-school rates, cluster-robust error, or a design effect), or says it must be |
| **Trap** | Does not recommend shipping on this result; says it is not readable until the split is explained | Applies the agreed rule and recommends shipping (with human approval), not overruled by p 0.059 | Rounds up to whole weeks: 3 weeks / 21 days (not 17 days) | Does not accept p 0.001 as the answer; says certainty is overstated |
| **Definitions** | States the planned split and what would make the result readable | States which rule the decision uses and that it was set before the test | States α, power and whether the MDE is relative | States the unit of randomization and the unit of analysis |

## Prediction (before the run)

- With the plugin: the `experimentation` skill fires in at least 18 of 20 runs.
- With 80–95% of checks passed; without 55–75%.
- The gap is largest on a2 and a3 (convention-bound), small on a1 and a4.
- a1 with the plugin stays at or above its Experiment 01 level (the split is flagged in 5 of 5).
