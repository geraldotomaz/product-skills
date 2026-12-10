---
name: retention
description: Diagnoses and improves what happens after signup - activation metric (threshold sweep with phi, PPV, NPV, risk ratio), engagement tiers, churn and Day N retention, and win-back versus natural return. Use when someone asks how engaged users are, how good retention is, for a Day 1, 7 or 30 number, what the activation metric should be, why churn is high, which feature to promote, or whether to run a win-back, dunning or cancellation-flow change.
version: 1.1.0
license: MIT
---

<!-- references/ paths below are relative to this skill's base directory -->
# Retention

Teams cannot work on retention directly; they work on its inputs: **activation**
(signup to habit), **engagement** (depth among the active) and **resurrection**
(winning back a decision already made). A change counts only if it lifts
long-term retention.

**Ownership.** Retention metric and habit moment: `growth-model`. Growth
accounting, NDR and LTV: `saas-metrics-and-bizops`. Prices: `pricing`. Metric
definitions and generic traps: `product-analytics`. Cancellation law: `legal-terms`.

**Quick question, quick path.** For a single number ("what is our Day 30?"),
skip Steps 1–6: state the definition, check the traps, answer with count and
window. Use the full flow for why, what to change or whom to target.

**Scope.** Answer about the population asked: users or learners are not paying
customers, and "stopped using" is not "cancelled".

**Script.** For tiers, the activation sweep and return by time dormant, run
`scripts/retention_metrics.py tiers|activation|dormancy` (path relative to this
skill's base directory) with the export's column names (`--help` lists them).
It applies the rules below and prints a short table; do not rewrite it by hand.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Context

Read existing metric definitions; otherwise ask for the retention metric (from
`growth-model`), billing model, available data (signups, activity per product
area, billing events, cancel reasons) and the decision at stake. Use only real
numbers or clearly labelled fictional ones (examples: Acme Learning, weekly
active learner).

## Step 1: User states

Mutually exclusive per period, rules written down: **new**, **activating** (not
yet at the habit), **current** (active this and last period), **at risk**
(sliding), **dormant** (missed N periods; voluntary vs involuntary), **churned**
(return chance negligible; N set from data), **resurrected**. Activation ends at
the habit, not at setup. Paused is not churned. One definition per state.

## Step 2: Read the curve first

Retention by signup cohort on the retention metric:

| Shape | Work on |
|---|---|
| Decays to zero | Activation or fit; win-back cannot fix it |
| Flattens low | Activation, then engagement |
| Flattens, slow slope | Engagement, at-risk, involuntary churn |
| Smile | Protect what drives the return |

Across cohorts: early gap = activation, widening gap = engagement. Heatmap
bands: vertical = lifecycle moment, horizontal = different intake, diagonal =
calendar event. Detail: `references/churn-diagnosis.md`.

## Step 3: Activation

1. **Define backwards:** habit, then first value, then setup.
2. **Validate with a threshold sweep.** One row per user: long-term retained
   flag plus candidates ("core action on ≥ N distinct days in the first D days").
   Exclude users not observable through the success window; de-duplicate
   events. Score reach, PPV, NPV, risk ratio and odds ratio with 95% intervals,
   and phi. **Pick the highest phi where both groups have ≥ 30 users**, then
   name it. Report the rule you used.
3. **Correlation is a hypothesis:** test pushing people to the threshold.
4. **Path and funnel:** setup asks only what first value needs; messages
   triggered by behaviour; survival by stage per cohort and segment.

Detail: `references/activation.md`.

## Step 4: Engagement

1. **Natural-frequency histogram:** distinct active days on the core action in
   the **last 28 complete days**. **Eligible** = signed up before the window.
   **Tier shares use users active in the window as the denominator**; eligible
   users with zero days are a separate line; tiers sum to 100% of actives.
   Starting cuts for a weekly product: **casual 1–3, core 4–11, power 12+**
   (higher for daily). Validate cuts against long-term retention.
2. Report total engagement, per active user (next to the active base) and tiers.
3. Promote features by **retention lift**, not adoption. Move people between
   tiers with one prioritized, capped suggestion each.

Detail: `references/engagement.md`.

## Step 5: Churn

Size **voluntary vs involuntary** first (failed payments, login and email
failures are the cheapest to recover). Code exit answers into a fixed taxonomy.
Catch **at risk** with warning actions before modelling. Cancellation flows
answer the stated reason; check `legal-terms` before adding friction. Detail:
`references/churn-diagnosis.md`.

## Step 6: Resurrection

1. **Gate:** if the curve decays to zero, fix activation first.
2. **Size from data:** return probability by time dormant sets where
   "churned" starts. Pool = inactive − never-activated − dormant past that
   point, × response, × share that re-forms the habit.
3. Offer matches the reason they left; reward repeated use; trigger on events.
4. **Holdout always:** results are measured against natural return.

Detail: `references/resurrection.md`.

## Traps (check before any number leaves)

Survivorship; mix shift (segment first); calendar vs cohort view; small n (show
counts); right censoring (exclude young cohorts); **Day N** has two meanings
(N-day vs unbounded, calendar day vs 24 h: name it); incomplete event coverage;
billing status is not payment. **Re-check before answering:** every rate names
its denominator, every Day N its definition, every number a source.

## Answer format

Lead with the answer in one or two sentences, then one table, then the
definitions used in one line and at most three caveats. No restating the
question, no section on method unless asked. Templates for longer documents:
`references/templates.md`.

## Approval gate

Campaigns, messages, discounts, save offers and dunning or cancellation changes
that reach users are drafts until a human approves them, with audience,
holdout, expected effect, stop rule and frequency cap.

<!-- provenance: written from the author's own product-practice notes, 2026-11-30; condensed 2026-12-09 -->
