---
name: growth-model
description: Growth as compounding loops - use case canvas, retention metric (cadence x value action x actor), habit and acquisition loops, viral k per cycle, a cohort model that projects active users, and prioritized growth experiments. Use when someone asks to project or forecast active users, what a retention or loop change is worth, to define a retention metric, to design notifications or habit triggers, to choose acquisition channels or loops, or to prioritize growth experiments.
version: 1.0.0
license: MIT
---

<!-- references/ paths below are relative to this skill's base directory -->
# Growth Model

Think in compounding loops, not funnels. A funnel leaks at every step. A loop feeds its output back in as input. Keep the approach systematic and repeatable.

The model has three inputs that reinforce each other:

```
RETENTION & ENGAGEMENT (the core engine)
ACQUISITION (powered by loops)
MONETIZATION (powered by engagement depth)
```

- Retention powers acquisition: more retained users means more sharing and user-generated content, more revenue to reinvest, and a higher LTV that can afford a higher CAC.
- Retention powers monetization: more retained months means more chances to upgrade, and deeper engagement triggers higher tiers.
- Monetization funds the paid loops. Acquisition brings more data, which improves the product and therefore retention.

**Ownership:** pricing, value metric and willingness to pay belong to `monetization-strategy`. LTV:CAC, payback, NDR, growth accounting and cohort charts belong to `saas-metrics-and-bizops`. Touchpoints, audience targeting, messaging and budget split belong to `gtm-marketing-lead`. Link to those skills instead of redoing their work.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Read the project's product docs if they exist (ICP, positioning, pricing, launch phase, channels). Otherwise ask for: the product, who pays and who uses, the current stage (validation or scale), the available data (events, cohorts) and the constraints. Never guess at positioning or ICP.

## Step 1: Use case canvas (do this before any metric)

Define five elements for each use case. The details are in `references/retention-and-habits.md`.

1. **Problem**, in the user's own words (from interviews with healthy users *and* with target users you are not reaching yet)
2. **Persona**: demographics (B2C) or firmographics (B2B). If two personas use the product differently, split them into separate use cases.
3. **Alternatives**: what users would do if your product didn't exist. This is not the competitor list. For Acme Learning, the real alternative to a course is a free video playlist, not another course platform.
4. **Why**: the core motivation (personal, financial or social) plus a specific differentiator against those alternatives
5. **Frequency**: daily, weekly or monthly cadences can form habits. Quarterly or less is a low-frequency risk: you have to win users back each time, or add a use case that happens more often.

Then name the **dominant use case** (put 75%+ of effort there), the **anti-use cases** (who you are not building for), and how the use case will evolve.

## Step 2: Retention metric (cadence × value action × actor)

Combine **cadence** (how often), **value action** (what counts as getting value) and **actor** (who). For example, a Weekly Active Learner is someone who completed at least one learning activity that week.

- **Cadence:** form a hypothesis about how often the problem naturally occurs, then check it against a frequency histogram of successful users.
- **Value action:** test several candidate actions with retention cohorts. Choose the one whose curve flattens, and flattens highest. It must **predict** retention.
- **Actor:** name it after the core action or the persona. Fall back to "user" only if neither works.

The choice cascades into everything else. "Logged in" leads you to build login bait. "Completed a learning activity" leads you to build value.

## Step 3: Engagement and habit loops

Retention measures breadth (were they active at all?). Engagement measures depth (how active were they?).

- **Natural loop:** the user naturally hits the problem (trigger) → takes the core action → gets the value (reward) → comes back the next time.
- **Prompted loop:** a trigger you push through a channel. It can be based on time, a change in the system, the user's network, location, or a programmatic recommendation.
- **Ambient cue:** something in daily life cues the product (a commute, a revenue dashboard, a peer's badge).
- **Habit moment:** the user has done [action] at [frequency] for [time frame], for example weekly for 3 weeks in a row. Measure the median time it takes users to reach it.
- **Tapering:** in weeks 1–2, use many prompted triggers. In weeks 3–4, cut back and reinforce the natural loop. From month 2, keep triggers minimal and let the natural loop dominate.

Rules: every trigger drives the **core action**, not just an app open, and it must deliver the reward it promises. Watch for fatigue. The goal is to strengthen the natural loop, not replace it.

## Step 4: Acquisition loops

Apply three principles. The details are in `references/acquisition-loops.md`.

1. **Channel dynamics:** you don't control a channel's rules, and tactics wear out faster every year. Don't depend on a single channel.
2. **Product–channel alignment:** build the product *for* its channels. You can't bolt distribution on afterwards.
3. **Price–channel alignment:** ARPU limits CAC. Low ARPU needs virality or user-generated SEO. Mid ARPU can afford paid ads and content. High ARPU can afford sales.

There are four loop types: **viral, content, paid, sales**. Analyze each one by cycle time, conversion at each step, compounding rate, saturation risk and channel dependency. Measure a viral loop as **k per cycle, stated with its cycle time**, by signup cohort on activated users; the multiplier is 1 / (1 − k) for k < 1 (`references/acquisition-loops.md`).

**Two-sided marketplaces:** focus on supply first when the supply side brings its own demand (for example, creators bring their audiences). Then CAC applies only to the supply side, so you can afford a higher CAC per supplier. Evaluate every initiative by asking: "Does this bring more suppliers, or help existing suppliers bring more demand?"

## Step 4b: Quantitative model

When the question is "how many active users will we have", "what happens if
retention improves", or a target depends on growth, build the cohort
layer-cake model in `references/quantitative-model.md`: new activated users
per period, each cohort decaying on a retention curve by age, loops fed by the
previous period's actives, the starting base decaying on its own curve (never
re-added each period), calibrated against recent actuals before projecting.

## When the data is thin

- **Too few cohorts for the curve to flatten:** state retention as an assumption with a range, label anything borrowed from benchmarks, and set the date when real data will replace it.
- **Curve not flat yet:** do not project a floor; give scenarios and say which cohort age will settle the question.
- **Backtest off by more than a few percent:** fix the inputs before projecting, and report the error next to the projection.
- **Small cohorts:** pool them by month or quarter, show counts, and widen the ranges.

## Step 5: Growth experiments

1. **Observe:** look for drop-offs, cohort patterns and what users say.
2. **Hypothesize:** "We believe [change] will cause [metric] to [move] because [reason]."
3. **Prioritize:** impact × confidence ÷ effort, each scored 1–5, with the scales in `conversion-optimization` (`references/scoring-and-prioritization.md`), so every backlog in the team is comparable.
4. **Test:** change one variable, write the decision rule and sample size before launch, and keep a holdout group (design and readout in `experimentation`).
5. **Analyze:** compare against control and check second-order effects.
6. **Scale or kill:** decide quickly, document what you learned and update the model's assumptions.

A human approves before any experiment that sends messages to real users, changes prices or spends budget.

## Answer format

Lead with the answer in one or two sentences, then one table, then the
conventions used in one line and at most three caveats. No restating the
question, no method section unless asked.

## Deliverables

Templates are in `references/templates.md`: Use Case Canvas, Retention Metric, Engagement Strategy, Growth Model, Retention Analysis, Acquisition Loop, Experiment Brief, Channel Portfolio. Example numbers must be labeled as fictional or come from the user's own data.


<!-- provenance: ported from DuoAI agent growth-strategist.md, scrubbed 2026-11-29 -->
