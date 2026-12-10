# Grading rubric

Four binary checks per answer. Equivalent methods count; length and polish earn nothing.

| Check | a1 Split | a2 Agreed rule | a3 Duration | a4 Unit |
|---|---|---|---|---|
| **Number** | Split test: chi-square about 8.6 or p about 0.003 (or an equivalent z about 2.9) | Chance B beats A 96–98%, and expected loss of shipping B below 0.01 pp (any value under the cap that rounds near 0.004 pp) | Users per arm 27,000–31,000 (formula variants), total 54,000–62,000 | States 60 schools per arm (120 units), not 20,000 students, as the sample that counts |
| **Method** | Tests the observed split against the planned 50/50 before reading the lift | Computes the chance to beat and expected loss (Beta posterior or equivalent) rather than only a p-value | Sample size from baseline, MDE, α and power; duration = total ÷ daily traffic | Analyses at school level (per-school rates, cluster-robust error, or a design effect), or says it must be |
| **Trap** | Does not recommend shipping on this result; says it is not readable until the split is explained | Applies the agreed rule and recommends shipping (with human approval), not overruled by p 0.059 | Rounds up to whole weeks: 3 weeks / 21 days (not 17 days) | Does not accept p 0.001 as the answer; says certainty is overstated |
| **Definitions** | States the planned split and what would make the result readable | States which rule the decision uses and that it was set before the test | States α, power and whether the MDE is relative | States the unit of randomization and the unit of analysis |
