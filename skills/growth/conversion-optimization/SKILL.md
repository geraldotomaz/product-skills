---
name: conversion-optimization
description: Audits and improves conversion on landing, pricing, signup and checkout pages - locates the leak with funnel data, audits clarity, friction, trust and motivation, scores issues by severity and evidence, and turns them into prioritized test hypotheses. Use when a page or form is not converting, for a landing-page or signup audit, when trial-start or checkout completion drops, before redesigning a pricing or signup page, or to build a test backlog.
version: 1.0.0
license: MIT
argument-hint: "[url, screenshot, or page/flow name]"
---

<!-- references/ paths below are relative to this skill's base directory -->
# Conversion Optimization

Conversion work is about removing the reasons a motivated visitor does not act,
and adding the reasons a hesitant one would. Opinions about button colors are
cheap; this skill ties each recommendation to a specific visitor, a specific
step, a specific piece of evidence and a way to verify the result.

**Ownership:** full flow design and states belong to `ux-designer`; user interviews and usability tests belong to `ux-research`.
Metric definitions, tracking and data-quality checks belong to
`product-analytics`. Messaging and positioning belong to
`positioning-and-messaging`. Pricing and packaging decisions belong to
`monetization-strategy`. Loop-level growth experiments sit in `growth-model`.
This skill owns the conversion audit, the hypothesis backlog and the handoff to
`experimentation`, which designs and reads the tests. Link to those skills rather than redoing their work.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Guardrails

- **Recommend, don't publish.** Changing a live page, form, price display or
  email, launching or stopping an A/B test, changing traffic allocation, or
  touching ad campaigns requires explicit approval from a human. Prepare the
  change and the test brief; a person ships it.
- **No dark patterns.** No fake scarcity or countdowns, pre-checked add-ons,
  hidden fees revealed at the last step, confirm-shaming, or cancellation
  mazes. They lift a short-term number and cost trust, refunds and often legal
  exposure.
- **Respect privacy.** Session recordings and form analytics must mask inputs;
  never copy personal data into the audit.
- **Label numbers.** Use the user's real data with source and date, or label
  examples as fictional (Acme Learning, an imaginary learning app).

## Step 0: Gather context

Ask for, or read if available:

1. The page or flow (URL, screenshots on desktop **and** mobile, or the code).
2. Its single primary goal (one conversion event) and any secondary goals.
3. Who arrives and from where: main traffic sources, campaigns, keywords or
   ads that point here, new versus returning visitors.
4. The funnel numbers for each step, by device and source, for a stable period
   (at least 2–4 weeks), with the metric definitions.
5. What has already been tried or tested, and the results.
6. Constraints: brand, legal, engineering capacity, traffic volume.

If funnel data is missing, say so: the audit becomes heuristic-only and every
finding is capped at low confidence until measured. Ask `product-analytics` to
check the tracking if numbers look suspicious.

## Step 1: Locate the leak with data

Before judging the page, find where people drop.

1. Draw the funnel as observable steps, e.g. ad click → landing view →
   CTA click → signup form start → form submit → email verified → first lesson.
2. For each step, record entrants, completers and step conversion, split by
   **device** and **traffic source** at minimum. Cut device by class and OS family
   (desktop, iOS, Android), not by raw browser or user-agent strings, which split
   the funnel into slices too small to read. If the project defines its own
   segments (in `CLAUDE.md`, `AGENTS.md` or a metrics doc), use those instead.
   Read new and returning separately.
3. Find the step with the largest **absolute** loss of potential conversions,
   not just the lowest rate. A 60% step with huge volume can matter more than a
   20% step with little.
4. Compare with the same step's own history and its other segments before any
   external benchmark. A mobile step converting at half the desktop rate is a
   stronger signal than an industry average.
5. Add qualitative evidence for that step: session recordings, scroll and click
   maps, form-field analytics (time per field, refills, abandonment field),
   on-page polls ("What's stopping you today?"), support tickets, sales-call notes.

Sanity-check sudden changes as a measurement problem first (tracking, bot
traffic, campaign mix) using the diagnosis steps in `product-analytics`.

## Step 2: Audit the page or form

Audit in priority order. Earlier dimensions usually matter more, because a
visitor who does not understand or care about the offer will not be saved by a
shorter form.

| # | Dimension | Core question |
|---|---|---|
| 1 | **Value proposition clarity** | In five seconds, can a first-time visitor say what this is, who it is for, and why it beats the alternative? |
| 2 | **Relevance to traffic source** | Does the page continue the promise of the ad, email, search query or link that brought them (message match)? |
| 3 | **Friction** | What effort, confusion, steps, fields, waiting or uncertainty stands between intent and completion? |
| 4 | **Trust and anxiety** | What would make a cautious visitor hesitate (risk, credibility, privacy, price surprise), and what answers it? |
| 5 | **Motivation and urgency** | Is there a real, honest reason to act now rather than later? Are benefits concrete? |
| 6 | **Mobile and accessibility** | Does all of the above hold on a small screen, slow network, thumb input, and with assistive technology? |

Also note **distraction** (competing CTAs, exits, navigation on a focused page)
under friction, and **clarity of the CTA** (does the button say what happens next?)
under value proposition.

Read `references/audit-checklists.md` for the checks per dimension and the
specific checklists for landing, pricing, signup, checkout and long forms.
For flow-level problems (step order, states, error recovery), apply `ux-designer`.

## Step 3: Score each issue

Write each finding as a row: location, observation, which dimension, and the
evidence. Then score it on two axes:

- **Severity (heuristic), 1–3:** 3 blocks or misleads many visitors at a
  high-volume step; 2 causes hesitation or extra effort; 1 is polish.
- **Evidence, 0–3:** 0 opinion only; 1 a heuristic or best practice; 2 one
  data source points to it (analytics, recordings, survey); 3 two or more
  independent sources agree, or a past test in this product.

Severity × evidence gives a quick triage. High severity with low evidence is a
research task before it is a test. Read `references/scoring-and-prioritization.md`
for the full rubric and a worked example.

Some issues need no test: broken elements, errors, missing mobile layout, a CTA
that leads nowhere, unreadable contrast. Mark them **fix now** and send them to
engineering with human approval.

## Step 4: Write hypotheses

Every testable issue becomes a hypothesis in this form:

> Because we saw **[evidence]** at **[step]** for **[segment]**, we believe that
> **[change]** will cause **[primary metric]** to **[direction and rough size]**,
> because **[mechanism, tied to one audit dimension]**. We will know by
> **[metric, guardrails, duration]**.

Fictional example: "Because 41% of mobile visitors from paid social leave the
pricing page without scrolling past the plan cards, and polls mention 'not sure
which plan', we believe adding a two-question plan picker above the cards will
raise mobile plan-selection rate by 10–15% relative, because it reduces choice
friction. Primary metric: plan selected / pricing page views (mobile, paid
social). Guardrails: refund requests, annual-plan share. Two weeks or until the
planned sample is reached."

One change per hypothesis where possible. If several changes ship together
(a redesign), say that the test answers "is the new page better", not "which
change helped".

## Step 5: Prioritize

Score each hypothesis on **impact**, **confidence** and **effort** (1–5 each).
Priority = impact × confidence ÷ effort.

- **Impact** comes from the volume at that step × the plausible lift × the
  value of the conversion. Use the funnel numbers, not instinct.
- **Confidence** comes from the evidence score in Step 3 plus prior results.
- **Effort** includes design, engineering, legal review and the time to reach
  a readable sample at current traffic.

Then sanity-check the ranked list: is the top of the backlog still focused on
the biggest leak from Step 1? Avoid a backlog of easy cosmetic tests that
together cannot move the number.

## Step 6: Choose the validation method and hand off

Pick the lightest method that can answer the question:

| Situation | Method |
|---|---|
| Clear bug or broken element | Fix now (with approval), monitor before/after |
| Enough traffic for the planned minimum detectable effect | A/B test |
| Too little traffic | Larger, bolder changes; sequential before/after with XmR limits; usability testing; preference or first-click tests |
| Strategy is uncertain (what to say) | Message testing, interviews, smoke tests via `ux-research` and `positioning-and-messaging` |

For anything going to an A/B test, hand the hypothesis to `experimentation`,
which writes the test brief (decision rule, unit, metric and guardrails, sample
size, whole-week duration, stopping rules), reads the result and logs it. A
human approves the brief before the test launches. Afterwards, update the
confidence of related hypotheses in the backlog with the logged result.

## Deliverable: conversion audit

```
Page / flow:            Goal:            Period and data sources:
Funnel summary:         step | entrants | conversion | device split | biggest loss
Top issues:             # | location | observation | dimension | severity | evidence
Fix-now list:           items with no test needed (awaiting approval)
Hypothesis backlog:     # | hypothesis | impact | confidence | effort | priority | method
Next 1–3 tests:         brief links, awaiting approval
Open questions:         what data or research would change the ranking
```

Keep the summary to what a decision-maker needs in one screen; the rest goes
into appendices.

<!-- provenance: written from the author's own product-practice notes, 2026-11-30 -->
