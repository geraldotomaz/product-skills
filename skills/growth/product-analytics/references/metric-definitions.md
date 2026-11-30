# Metric trees, north stars and metric specs

All numbers below are fictional and belong to Acme Learning, an imaginary
subscription app for adult learners.

## 1. Choosing a north-star metric

A north-star metric counts the value customers receive, in a way that also
predicts the business outcome. Test a candidate against these questions:

| Test | Passes if |
|---|---|
| Value | It goes up only when users actually get value (not when they merely log in) |
| Leading | It moves before revenue and retention do, so teams can react |
| Actionable | Several teams can name a lever that moves it |
| Understandable | Anyone in the company can say what it counts in one sentence |
| Hard to game | Inflating it without creating value is obviously wrong |
| Measurable now | The events or tables that compute it exist and are trusted |

Fictional candidates for Acme Learning:

| Candidate | Verdict |
|---|---|
| Monthly logins | Fails "value": rewards notification spam |
| Revenue | Lagging; few teams can move it directly |
| Weekly Active Learners (≥1 lesson completed in the week) | Passes; cadence matches how people study |
| Lessons completed per week | Good input metric, but rewards binge use by a few users |

Pick the cadence from how often the underlying need occurs, then check it
against a frequency histogram of successful users (see `growth-model`).

## 2. Building the tree

1. Write the north star at the top with its exact definition.
2. Break it into components that add up or multiply out to it. Prefer
   decompositions that are mathematically complete:
   - **Additive:** active = new active + retained + resurrected.
   - **Multiplicative:** new active = signups × activation rate.
3. Keep going until each leaf is something a team can change with a shipped
   solution within a quarter.
4. Next to each node, write the owner and the current value with its date.
5. Mark nodes you cannot measure yet. They are instrumentation backlog, not
   blanks to guess at.

```
Weekly Active Learners  (12,400, fictional)
├── New activated learners ........ signups × 7-day activation
│   ├── Signups ................... traffic × signup conversion   [growth team]
│   └── 7-day activation .......... onboarding, first-lesson UX   [onboarding team]
├── Retained learners ............. last week's actives × week-over-week retention
│   ├── Lesson quality ............ completion rate per lesson    [content team]
│   └── Reminders ................. reminder → lesson conversion  [engagement team]
└── Resurrected learners .......... dormant pool × win-back rate  [lifecycle team]
```

## 3. Levels and attribution

| Level | Typical owner | Example |
|---|---|---|
| Company | Leadership | Revenue, active base, churn |
| Area | Product leader | Activation, retention, monetization |
| Team | Product manager | 7-day activation for new learners |
| Solution | Squad | Adoption and effect of a new placement quiz |

Rules:
- Each solution gets its own scorecard. The area metric appears on it as one line,
  the one you expect to move.
- When two solutions ship together, attribute effect at the solution level (with a
  holdout or a staggered rollout), not from the area metric.
- When a solution hits its target and further increments no longer move the team
  metric, stop optimizing it. The order is: improve the existing solution →
  build a new one for the same metric → redefine the metric, the last only with
  data showing the ceiling.

## 4. Solution scorecard template

| Line | Metric | Current (date) | Target | Notes |
|---|---|---|---|---|
| Adoption | % of eligible users who used it at least once | | | |
| Repeat use | % of adopters who used it again in N days (skip if one-off) | | | |
| User value | Outcome for the user (task success, time saved, fewer errors) | | | |
| Team metric | The metric the team owns | | | |
| Higher metric | The single area/company metric expected to move | | | |

Targets come from the size of the problem and comparable past results, not from
optimism. A guardrail row (support tickets, refunds, latency) is often worth adding.

## 5. Metric spec template

```
Name:
Question it answers:
Numerator:
Denominator:
Unit of analysis:            (account / user / device / session / order)
Window:                      (relative to an anchor event, or calendar period)
Anchor event:                (e.g. signup, first purchase)
Filters / exclusions:        (test accounts, staff, refunds, bots)
Source of truth:             (layer + table type, not credentials)
Known gaps:                  (surfaces not covered, start date of tracking)
Maturity rule:               (cohorts excluded until the window has closed)
Related definitions:         (other live versions of the same word and how they differ)
Owner / last changed:
```

## 6. Words that usually have several live definitions

Write the chosen one every time you use the word:

- **Active:** did any event / did a value action / holds a valid subscription.
- **Paying:** was charged this month / has a current paid subscription / paid
  within their own billing cycle (annual plans fail a fixed 30-day test).
- **Churned:** cancelled / not renewed / inactive for N days.
- **Converted (trial):** any paid charge after the trial by the same account, not
  "currently on a paid plan" (people change plans and drop out of that filter).
- **Lift:** retention ratio of adopters versus non-adopters, with the adoption
  window stated (7 days and 28 days give different answers).
