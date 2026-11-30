# Retention, Use Cases and Habit Loops: Detail

Examples use **Acme Learning** (fictional): course creators (the supply side) offer an AI practice coach to their learners (the demand side).

## Why retention is the engine

- Revenue retention is consistently among the strongest predictors of software valuation. Compare similar companies and the gap in retention usually explains the gap in outcome.
- **Retention is a silent killer** for three reasons:
  1. Its long time horizon gets it deprioritized.
  2. The wrong metric hides it (MAU looks healthy while DAU collapses).
  3. Breadth without depth: users are counted as "retained" but barely active.

## Use case canvas: how to uncover each element

**Problem:** ask open questions, never "what problem does this solve?" Better: "Why did you sign up?", "What did you use before?", "When do you typically use it?"

**Persona:** split into separate use cases only when *usage behavior* differs (different alternatives, motivation or frequency). If several personas behave the same way, keep one use case.

**Alternatives:** ask "How did you solve this before us?" and "What have you stopped doing since?" Alternatives often have 10–1000× the usage of your direct competitors. That gives you a larger market and a sharper contrast for positioning. How often people use the alternative also shows the natural frequency of the problem.

**Why:**
- Core motivation: personal (save time, be more effective), financial (earn or save money), or social (status, belonging).
- Differentiator: it must be specific. "Better" or "easier" doesn't count. "All-in-one instead of stringing together ten tools" does.

**Cadence spectrum:** daily, weekly and monthly can form habits. Quarterly, yearly and multi-year are low-frequency and must be re-won each time.

### Example (fictional)

| Element | Creator use case (dominant) | Learner use case |
|---|---|---|
| Problem | "Completion is low and I can't support every student by hand without hiring." | "I buy courses and never finish. I need something that adapts to me and shows progress." |
| Persona | Coach or membership operator with an established paying audience | Professional learner following one creator |
| Alternatives | Course host + chat group + manual support | Free videos, another unfinished course, expensive 1:1 coaching |
| Why | Personal (scale without spending more time) + financial (less churn). Differentiator: "I see who is progressing while the coach works 24/7." | Personal (real progress). Differentiator: "It knows where I am." |
| Frequency | Weekly (habit-forming) | Daily to weekly (habit-forming) |

Anti-use cases: enterprise LMS buyers, passive content consumers, creators with no audience.

## Cadence × value action × actor: how to define each part

**Cadence**
- A. Qualitative hypothesis, based on an analog behavior in the real world (for example, browsing a magazine works as an analog for a visual discovery app).
- B. Frequency histogram: for *successful* users only (joined more than N days ago and active in the last N days), count how many days each was active in the period.
- C. Compare the two. If they match, use that frequency. If the hypothesis is higher than the data, the product may not be solving the problem, you may be looking at the wrong users, or the hypothesis is wrong. If the hypothesis is lower than the data, good news: set the frequency closer to what the data shows.

**Value action:** list candidate actions. For each, build a cohort of users who perform it in successive periods and compare the retention curves by **shape** (does it flatten?) and **rate** (where does it flatten?). The action must predict retention: users who do it retain better, *and* most retained users do it.

**Actor:** name it after the core action (Commenters, Listeners), the persona (Hosts vs Guests), or fall back to User.

Example metrics (fictional): **Weekly Active Creator**, a creator who viewed the learner-insights dashboard that week. **Weekly Active Learner**, a learner who completed at least one learning activity that week.

## Prompted trigger types

| Type | Supply-side example | Demand-side example |
|---|---|---|
| Time | "Your weekly learner report is ready" | "Your streak ends tonight" |
| Change | "3 learners finished Module 2" | "Your coach posted a new challenge" |
| Network | "5 learners asked about pricing this week" | "A peer beat your quiz score" |
| Location | Rarely relevant to digital products | — |
| Programmatic | "Learners are stuck on Module 3. Consider adding an exercise." | "You're ready for the next level" |

**Channel fit:** push for anything time-sensitive, email for digests, in-app for contextual nudges, regional messaging apps where the market expects them, SMS only for account or payment issues.

## Engagement depth metrics (set your own targets)

| Metric | What it measures |
|---|---|
| Sessions per week | Visit frequency |
| Core actions per session | How deep each visit goes |
| Time per session | Session quality (look for a healthy range, not a maximum) |
| Feature breadth | How many distinct value features are used |
| Streak length (median) | Habit consistency |
| Notification → action rate | How well prompted triggers work |
| Unprompted vs prompted session ratio | Habit maturity (unprompted should dominate by month 2) |

## Value loop between the two sides

In a two-sided product, look for a loop that crosses both sides. For example: learners engage → events are generated → the creator sees insights → the creator improves the material → the learner experience improves → learners retain → the creator retains. Measure each link: do creators actually look at the insights, act on them, and does acting on them move learner metrics?
