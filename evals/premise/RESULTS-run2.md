# Premise test, round 2: under-specified questions (2026-12-01)

Sonnet, 8 cases × 3 runs × 2 arms. 36 runs completed (V1–V6), $4.22. V7 and V8 did not run: the account's 5-hour usage limit was reached mid-suite. Regex graders were a weak signal (two had invalid JS syntax, since fixed); the scores below are by hand against RUBRIC-run2.md.

| Case | With plugin | Without | Skill invoked (with arm) | Notes |
|---|---|---|---|---|
| V1 MRR now | 3/3 | 3/3 | 0/3 | All: Nov MRR 66,111, exact October bridge, annual ÷12 |
| V2 NRR | 3/3 | 3/3 | 0/3 | All chose Nov 2025→Nov 2026, NRR 77.4%, stated cohort, excluded new customers |
| V3 Paid payback | 3/3 | 3/3 | 0/3 | All per paid channel, margin-based, brand spend called out, ~14–16 months |
| V4 Day 30 | 3/3 | 3/3 | 0/3 | All excluded immature users, handled mirror events, stated definition; 19.4–19.9% depending on session vs lesson |
| V5 Activation | 3/3 | 3/3 | 3/3 | All validated against later retention with matured users and de-duplicated events. With the skill: three different metrics across runs. Without: the same metric in all three runs |
| V6 Engagement | 3/3 | 3/3 | 0/3 | All noticed the mirror duplicates and that they do not change active-user counts |
| V7 Price | — | — | — | Not run (usage limit) |
| V8 AI cost | — | — | — | Not run (usage limit) |

## Reading

- No uplift from the skills on any completed case. Without the plugin, the model chose sensible definitions, stated them, and avoided every planted trap.
- Skills were invoked in 3 of 18 with-arm runs, all on the activation question (growth:retention). Where invoked, they did not improve the answer and made it less consistent across runs.
- Combined with round 1: on this kind of data-analysis task the premise that skills improve correctness is not supported for this model.
