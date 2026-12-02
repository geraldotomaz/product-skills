---
name: product-analytics
description: Runs product analysis end to end with any SQL warehouse, BI tool and event analytics product (GA4, Amplitude, Mixpanel and similar). Covers metric trees and north-star metrics, precise metric definitions (numerator, denominator, window, filters), event taxonomy and tracking plans, data-quality checks before a number is trusted, segmentation and cohort analysis, step-by-step diagnosis of a metric change, common measurement traps, query hygiene, and a decision memo with a stated confidence level. Use when someone asks "why did this metric drop/spike", whether an A/B test result means we should ship, before writing the first query of any analysis, when defining or auditing a KPI or north-star metric, when writing or reviewing a tracking plan or event names, when building a BI card or dashboard, or before a number leaves the team in a report, deck or memo.
version: 1.0.0
license: MIT
---

# Product Analytics

Most wrong numbers are not arithmetic mistakes. They come from measuring in the
wrong place, joining on the wrong key, dividing by the wrong population, or
trusting an event that does not measure what its name says. This skill puts two
decisions around every analysis:

1. **Before the first query:** decide *where* and *how* the thing is measured.
2. **After the last query:** decide *what this data cannot tell you*, and write it down.

Everything in between is easier than those two decisions.

**Ownership:** retention metric design and habit loops belong to `growth-model`.
Growth accounting, unit economics and investor metrics belong to
`saas-metrics-and-bizops`. Page and form conversion work belongs to
`conversion-optimization`. Flow design belongs to `ux-designer`. This skill owns
measurement: definitions, instrumentation, data quality, analysis method and how
findings are reported. Link to those skills instead of redoing their work.

## Guardrails (always on)

- **Read-only by default.** Run SELECT queries and read saved questions. Creating,
  editing or deleting a saved card, dashboard, alert, scheduled delivery or
  table, or sending anything to a channel or inbox, requires explicit approval
  from a human in this conversation. Ask, show what will be written, then act.
- **Aggregate in the query, not afterwards.** Results should contain counts,
  rates and distributions. Never pull emails, names, phone numbers, document
  numbers, payment details or free-text user content into an output when the
  question is "how many". If a row-level sample is truly needed for debugging,
  use opaque ids, keep it out of any shared artifact and say so.
- **Label every number.** Real numbers come from the user's data with source and
  date. Examples in this skill are fictional (a learning SaaS called Acme
  Learning). Never present an estimate as an actual.
- **Look for what already exists first.** Search the BI tool, the data catalog,
  past analyses and team channels for an existing card, definition or study
  before building a new one.

## Step 0: Frame the question

Write one sentence: *who* needs *what decision* by *when*, and what they will do
differently depending on the answer. If nothing changes either way, say so and
offer a smaller question. Then note the stakes: an exploratory read for the team
needs less evidence than a number going to leadership or into a public deck.

## Step 1: Place the metric in the tree

Find where the metric sits before measuring it. A metric tree links a north-star
metric down through input metrics to the levers a team actually controls.

```
North star: Weekly Active Learners (completed ≥1 lesson in the week)
├── New learners activated this week
│   ├── signups × activation rate (first lesson within 7 days)
├── Retained learners (active last week and this week)
└── Resurrected learners (inactive ≥2 weeks, active this week)
```

- A team should own a metric it can move and prove it moved, usually one or two
  levels below the north star. Too high and attribution is impossible; too low and
  nobody cares.
- A solution's scorecard has about five lines: adoption, repeat use (if the
  feature is meant to be used repeatedly), user value, the team's metric, and the
  one higher-level metric it is expected to move. Leave a line empty when it
  does not apply. Ask: in a year, if only these lines improved, was the work worth it?
- A higher-level metric never proves a lower-level solution worked. If two
  changes ship in the same window, the top metric cannot tell them apart.

Read `references/metric-definitions.md` for the tree method, north-star tests
and the scorecard template.

## Step 2: Define the metric precisely

Every metric in an output gets a written spec. If any field is unclear, the
metric is not ready.

| Field | Example (fictional) |
|---|---|
| Name | Lesson activation rate |
| Numerator | Distinct learners who completed ≥1 lesson within 7 days of signup |
| Denominator | Distinct learners who signed up in the cohort period |
| Unit of analysis | Learner account (not device, not session) |
| Window | 7 days relative to each learner's signup, not a calendar week |
| Filters | Excludes internal and test accounts; includes all plans |
| Source of truth | Warehouse domain table for lessons; events only for the funnel steps |
| Maturity | Cohorts younger than 7 days are excluded (not counted as zero) |
| Owner and version | Who maintains it, and when it last changed |

When an organization has several live definitions of the same word ("active",
"paying", "churned"), list them side by side and state which one you used and
why. A term with no agreed definition belongs in the BI tool's glossary or the
saved card's description, not in someone's head.

## Step 3: Check the instrumentation

Before trusting an event, know its contract: **event** (what happened, object
plus past-tense verb, e.g. `Lesson Completed`), **properties** (how it happened,
e.g. `course_id`, `lesson_type`), and **trigger** (the exact user or system
action that fires it).

Two laws prevent most instrumentation mistakes:

- **An event records what the screen showed; a domain table records what
  happened.** Read revenue, plan sold and subscription state from the system of
  record, not from client-side events or ad-platform conversions.
- **Absence of an event is not absence of the behavior.** Before concluding
  "nobody does X", confirm the event existed and fired correctly for the whole
  window.

Read `references/tracking-plan.md` to design or audit a tracking plan
(naming, intent/success/failure events, consolidation, QA, and the first-version
size budget).

## Step 4: Choose the source and check data quality

Start with the cheapest source that *could* answer the question. It either kills
the idea quickly or shows that you need the expensive source.

Know the layers in your warehouse (raw replicas → cleaned/staging → modeled
domain tables → curated analytics marts) and which one the data team designates
for analysis. Use the designated layer by default. If you use another layer,
write down why.

Run these checks before reading the result (queries in `references/query-hygiene.md`):

1. **Freshness:** has the period you are reading finished loading? A partial day
   undercounts and can flip the mix between sources that load at different times.
2. **Coverage:** does the source include every product surface that matters
   (web, mobile, chat or messaging channels, API)?
3. **Join sanity:** count each side and the joined result. Nearly everything or
   nearly nothing matched means the key is wrong.
4. **Duplicates:** is the grain what you think? One row per user, or per user
   per something?
5. **Nulls:** a GROUP BY puts every null into one bucket that can look like the
   biggest customer.
6. **Series breaks:** migrations, plan renames, tracking changes or backfills
   inside the window. Plot the raw daily count before anything else.

## Step 5: Analyze

Run a short loop: **hypothesize → plan → analyze → challenge**, and repeat.

- **Hypotheses:** write 3–4 debatable, testable statements at a time, mixing
  obvious and unconventional ones. Rewrite them as evidence arrives.
- **Plan before the first query:** the analysis type (a quick pull to rule
  something out, then a slower segmentation to convince), the source, the
  confounders to control (day of week, holidays, campaigns, pricing changes,
  migrations, cohort maturity), and **what the table should look like if the
  hypothesis is true**. Without that sketch you will not know when to stop.
- **Tools:** segmentation, cohort tables and heatmaps, funnels read by cohort,
  risk ratio or correlation for "does doing X relate to Y", and a process
  behavior chart (XmR) to separate signal from noise. See
  `references/segmentation-and-cohorts.md`.

### Diagnosing a metric change

When someone asks "why did X drop?", work through this order and stop when the
change is explained:

1. **Is it real?** Freshness, tracking changes, definition changes, a broken
   join. Compare with an independent source.
2. **Is it outside normal variation?** Compare with the same weekday or period
   last cycle, and check it against XmR limits.
3. **Decompose the formula.** Rate = numerator / denominator: which one moved?
   Volume × mix × rate: did traffic mix shift between segments with different
   rates (a mix shift can lower the total while every segment is flat)?
4. **Locate it.** Cut by platform, channel, country, plan, new versus returning,
   and funnel step. Find the smallest slice that holds most of the change.
5. **Time it.** Match the start of the change to the timeline of releases,
   experiments, campaigns, pricing changes, outages and incidents.
6. **External causes.** Seasonality, competitors, platform policy changes.
7. **Confirm with a second cut** that would look different if you were wrong.

Read `references/segmentation-and-cohorts.md` for the full diagnosis worksheet.

### Reading an experiment result

Check sample ratio mismatch first (chi-square, observed vs planned split; p <
0.01 = not readable: report the mismatch and likely causes, not a lift). Then
the lift with a 95% interval and monthly impact; optionally P(beats control)
and expected loss (Beta-Binomial); Bonferroni for 3+ arms; guardrails and
novelty. Formulas: `references/experiment-readout.md`.

## Step 6: Challenge the finding

Before anything leaves the team, answer:

1. Does it hold in another window, another source, or another cut?
2. Is this the population you meant to reach, and how much of it does the
   finding cover?
3. What is the impact on the **whole** base, not just the segment? A large lift
   on a small segment is a small overall effect.
4. Could causality run the other way? (Engaged users join groups; groups may not
   create engagement.)
5. Is the segment behavioral, or a company label that confirms itself? (Paid
   users retain better partly because people who retain choose to pay.)
6. Is the source the designated one, and is the window complete for every cohort?
7. Does the finding happen to confirm what you hoped? Those errors survive
   longest. Ask someone, or a separate reviewer agent, to try to break it by
   re-running the queries.

Read `references/measurement-traps.md` for the catalogue of traps and how to
catch each one.

## Step 7: Decide, write and close the loop

A good insight is **actionable** (who, what, how much and the next step in one
sentence), **clear** (you can explain how you got there), **robust** (survived
Step 6) and **progressive** (it opens the next question).

> Not an insight: "38% of learners use flashcards."
> Insight (fictional): "Learners who finish a flashcard deck in week 1 are 2.1×
> as likely to be active in week 8 (n = 4,200, 95% CI 1.8–2.4); the reverse
> direction is not ruled out, so we propose a test that prompts decks in onboarding."

Write the output as a decision memo: conclusion first, in the present tense, with
the confidence level, what the data cannot say, and the decision requested. The
method notes and corrections go at the end, not in the opening. Use
`references/decision-memo.md` for the memo template, confidence levels, chart rules
and the recurring-report format.

- **Recurring questions become saved cards**, with the definition written in the
  card description. Saving, adding to a dashboard, or scheduling delivery needs
  human approval (see Guardrails).
- **Corrected numbers travel.** When a number changes, find the other documents,
  decks and cards that cite it and update them, or list them for the owner.
- **Stop** when time runs out (report what you have and where you stopped) or
  when variations stop producing anything new. "We don't know yet, and here is
  how we're finding out" is a legitimate update.

## Pre-publish checklist

- [ ] Metric spec written: numerator, denominator, unit, window, filters, source
- [ ] Designated source layer used, or the exception explained
- [ ] Load complete for the period; every cohort had the full window
- [ ] Join keys checked by counting both sides; no double counting; nulls handled
- [ ] Series breaks (migrations, tracking changes) checked
- [ ] Cohorts classified by state at entry, not by current state of a field that changes
- [ ] Survives another window or source; overall impact stated; reverse causality considered
- [ ] Confidence level and "what this cannot tell us" written
- [ ] No personal data in outputs; no write/schedule/send action without approval
- [ ] Chart titles state the conclusion; footer states n, window and source

<!-- provenance: written from the author's own product-practice notes, 2026-11-30 -->
