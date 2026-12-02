# Method tests, batch 1 (2026-12-02)

Methods added in commit 7f05631: SaaS metric conventions (`saas-metrics-and-bizops/references/conventions.md`, summarized in the skill body), cohort layer-cake model (`growth-model/references/quantitative-model.md`, Step 4b in the body), natural-frequency histogram (`retention/references/engagement.md` §3.1, one line in the body). Prompts in `prompts-v3.md`, rubric in `RUBRIC-v3.md`. Sonnet, 3 cases × 3 runs × 2 arms, $2.61.

| Case | Skill invoked (with arm) | With plugin | Without |
|---|---|---|---|
| W1 Paying customers and value | 2/3 | 3/3 headline 292 paying (11 excluded for failed or refunded charges); margin LTV ≈ $2,050 with churn ≈ 2.8% | 1/3 headline 292 (one reported 303, one gave both); LTV $1,430 / $2,000 / $1,970 (one run used 4% churn, counting plan changes) |
| W2 WAU projection | 1/3 | The invoked run used the full method (cohort decay with a floor, flat signup run rate, backtest, scenarios). The other two built simpler projections | 2/3 used cohorts and a backtest on their own |
| W3 Engagement | 0/3 | No histogram; general engagement overview | Same |

**Note (2026-12-02):** this round tested automatic invocation only. W2 and W3 were re-run with explicit invocation in `RESULTS-run5.md`; read the W3 row below as a triggering result, not as evidence about the skill's content.

## Findings

1. **When the skill fires, the method is used.** W1 and the one W2 run followed the convention or model from the skill body.
2. **Broad questions rarely fire a skill.** "How engaged are our learners?" never invoked `retention` despite the trigger phrase in its description; "Project weekly active learners" fired once in three. Specific nouns (paying customers, activation metric, Day 30) fire reliably.
3. **Method content must be in SKILL.md.** Runs that fired the skill read a reference file only 3 times in 9 invocations (by `cat`, not always fully). The activation method worked in round 3 because its decision rule was in the body.
4. Claude Code lists skill descriptions in full up to a per-description cap (1,536 characters by default) and a total budget; with 7 skills the listing fits, so missing triggers here are model judgment, not truncation.

## Consequences for the skills

- Put each method's decision rule and default convention in the SKILL.md body (a few lines); keep formulas and examples in `references/`.
- For consistency, tell users to invoke the skill by name for analysis work (`/growth:retention`, or "use the retention skill"). Recommended in the README.
