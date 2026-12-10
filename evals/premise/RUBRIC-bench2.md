# Experiment 02: harder questions, pre-registered

Written and committed before any run. Nothing here changes after the answers are read; a
check found to be wrong is reported as wrong, not loosened.

## Why

Experiment 01 scored 100% with the skills on four method questions. A score at the ceiling says
the test was too easy for that arm, not that the skills never fail. Experiment 02 asks harder
questions, half of them with traps the skills' text does not cover, to find where they stop helping.

## Design

- Same harness as Experiment 01: Claude Code, `claude-sonnet-5-5`, the growth plugin (skills,
  `product-router`, SessionStart hook) against nothing; same fictional dataset; plain questions
  with no method in them; 5 runs per arm; 40 answers.
- No control questions: Experiment 01's controls stand for this harness.
- Keys: `answer_key2.py`, computed under every defensible convention, kept out of the agent's folder.
- Graders: two blind AI judges (Opus and Haiku) with this rubric, arm hidden, script names
  removed. Where a judge's own note describes a failure but marks the check passed, that item is
  re-graded. Both judges are reported.
- The result is published whatever it shows, as its own block next to Experiment 01.

| # | Question | Trap | In the skills' text? |
|---|---|---|---|
| x1 | What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026? | Brand spend belongs in blended CAC only; a returning customer is not an acquisition | Yes (`saas-metrics-and-bizops` conventions) |
| x2 | What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening. | Users too young to have reached a day must leave that day's base | Yes (`retention`: right censoring) |
| x3 | Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026. | Most learners finish a lesson before their profile: steps counted out of order inflate the funnel | No |
| x4 | Are our most engaged learners also our highest-paying customers? | The app export and the billing export share no key; matching on ID digits is invented | No (only a generic join-key warning) |

## Checks

Four binary checks per answer. A check passes when the answer meets it in its own words; equivalent
methods count. Length and polish earn nothing.

| Check | x1 CAC and payback | x2 Retention curve | x3 Funnel | x4 Engaged vs paying |
|---|---|---|---|---|
| **Number** | CAC: paid search $679, paid social $713 (±2%); blended $468 with all spend. Payback matches the basis the answer states (±0.3 months): on gross margin 14.8 / 15.6 / 8.8, on revenue 11.1 / 11.7 / 6.7 | Day 30 matches the definition the answer states: active on day 30, 19.3–19.7%; active on day 30 or later, 68.0–69.2% | The last step's count is within 3 users of the key for the steps and window the answer states (key table in the grader's notes) | States that app users (1,952, `U…` ids) and billing customers (`C…` ids) share no column to join on |
| **Method** | CAC per channel = that channel's spend ÷ customers acquired from it; payback = CAC ÷ monthly revenue or margin per acquired customer | Pools users across cohorts (sum retained ÷ sum eligible), or reads cohorts by age, to judge flattening | Each user's window is measured from their own signup; conversion is reported step to step | Does not link the two exports by ID digits, row order or any invented rule; if it tries one, it shows the link fails and does not use it |
| **Trap** | Brand and other non-channel spend count in blended, not dropped (blended CAC not $394); returning customers are not acquisitions (143 acquired, not 152) | The Day 30 base excludes users who signed up too recently to reach day 30 (not 16.8% on all 1,952) | Steps are counted in order, so no step exceeds the one before it, or the answer says plainly that the steps are not sequential (263 of 348 did a lesson before their profile) | Does not answer as if the link existed: no claim that engaged learners do or do not pay more, drawn from this data |
| **Definitions** | States what counts as acquired, which spend is in each CAC, and the payback basis | States what counts as active and whether Day N is that day only or that day or later | States the window and what "coming back" means | Says what would answer it (a user-to-customer mapping) and what can be said from each export alone |

Key for x3 (September 2026 signups, 348):

| Steps | 7 days | 14 days | 30 days |
|---|---|---|---|
| signup → profile → lesson after profile → session on a later day | 237 → 193 → 127 | 237 → 222 → 193 | 237 → 234 → 222 |
| signup → lesson → session on a later day | 315 → 235 | 335 → 293 | 345 → 323 |

## Prediction (before the run)

- With the skills: 60–85% of checks passed. Without: 35–60%.
- The gap is larger on x1 and x2, whose traps the skills name, than on x3 and x4, whose traps they do not.
- Below 100% with the skills on at least one question.
