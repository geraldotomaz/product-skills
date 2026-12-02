# Premise test, round 3: retention skill with the activation method (2026-12-02)

Change under test (commit 8e7cf76): the `retention` skill gained the activation threshold sweep (2×2 table, PPV, NPV, risk ratio and odds ratio with 95% intervals, phi, default rule "highest phi where both groups have at least 30 users", eligibility and de-duplication) and a sharper description. Same V4 and V5 prompts as round 2. Sonnet, 3 runs × 2 arms each, $1.66.

| | V4 Day 30 (with / without) | V5 Activation metric (with / without) |
|---|---|---|
| Skill invoked (with arm) | 3/3 (round 2: 0/3) | 3/3 (round 2: 3/3) |
| Correct per rubric | 3/3 / 3/3 | 3/3 / 3/3 |
| Used phi to choose | — | 3/3 / 0/3 |
| Reported PPV and NPV | — | 3/3 / 0/3 |
| Risk ratio with 95% interval | — | 3/3 / 0/3 |
| Recommended metric | — | 4 lesson days in 14 (×2), 5 lessons in 14 days / 5 lessons in 7 days (×3) |

Without the skill in round 2, the same question produced "profile + 3 lessons in 7 days" in all three runs; in round 3, "5 lessons in 7 days" in all three. Each round was internally consistent, but the method was an eyeballed retention jump with no stated selection rule.

## Reading

- The trigger rewrite worked: the skill now fires on the Day 30 question (0/3 → 3/3).
- Accuracy did not change: both arms reached defensible answers.
- What changed is the method: with the skill, every run ran the threshold sweep and chose by an explicit, stated rule. That makes the answer auditable and repeatable across analysts, which is the value of a shared methodology, not arithmetic.
- The default rule did not make the chosen threshold identical across runs (two runs measured active days, one measured lessons). A tighter skill would also fix the unit of the candidate (distinct active days vs event counts) and the windows.
