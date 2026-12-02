# Method tests, batch 1 with explicit invocation (2026-12-02)

Round 4 (`RESULTS-run4.md`) mixed two questions: is the skill's content good, and does the model choose to invoke it? Here W2 and W3 are repeated with one added sentence in both arms: "If a skill named X is available, use it. Otherwise follow good analysis practice." This measures content. Prompts in `prompts-v4.md`. Sonnet, 2 cases × 3 runs × 2 arms, $1.82.

| Case | Skill invoked | With plugin | Without |
|---|---|---|---|
| X2 WAU projection (`growth-model`) | 3/3 | 3/3 cohort model with a retention floor and a backtest (error 1–4%), signup scenarios | 2/3 the same kind of cohort model with a backtest; 1/3 a "retained share of last week + new" model with no floor, which drifts to 750 if signups stop |
| X3 Engagement (`retention`) | 3/3 | 3/3 measured active days in the last 28 days; 2/3 reported tiers 1–3 / 4–11 / 12+ days. One run's tiers match the key once its denominator is limited to users active in the window (22/34/14 of all eligible = 31/49/20 of actives) | 0/3 any frequency distribution; reported DAU/MAU, lessons per active, retention by week |

## Reading

- **Content works when the skill is used.** The engagement method (natural-frequency histogram and tiers) appeared only with the skill: 3/3 vs 0/3. The projection method is mostly known to the model already; the skill made it consistent (3/3 vs 2/3) and avoided one weak model.
- **Round 4's W3 "0/3" was a triggering result, not a content result.** Triggering depends on the model and on how the user asks; it is reported separately from content from now on.
- Small skill fix: say explicitly that tier shares use users active in the window as the denominator, and report inactive eligible users as a separate line.
