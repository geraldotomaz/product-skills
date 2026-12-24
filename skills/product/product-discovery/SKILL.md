---
name: product-discovery
description: Turns evidence about customers into a chosen problem and a tested bet before anything is built. Frames the outcome, writes opportunities as customer problems (not features) with their evidence, compares them without a false-precision score, generates several solutions, lists assumptions across value, usability, feasibility and viability, and tests the riskiest with the cheapest method that could prove it wrong (commitment interviews, fake door, landing page, concierge, Wizard of Oz, prototype, spike), thresholds written first. Use when someone asks "what should we build next", "which of these problems should we solve", "customers keep asking for X, should we build it", "how do we validate this before building", "is there demand for this", "what is our riskiest assumption", "set up a fake door test", or has research findings and needs to decide what to do with them.
version: 1.0.0
license: MIT
---

# Product Discovery

Discovery decides **which problem to solve and whether the bet holds** before a
team spends weeks building it. Most wasted product work did not fail in
delivery: it shipped the right way for a problem nobody had, or for a solution
people said they wanted and then did not use.

The skill sits between strategy and design. `product-strategy` chooses the
segment and the big bets. This skill works inside one bet: it turns evidence
into opportunities, chooses one, and tests the riskiest assumption behind the
leading solution. Then the work goes to design and build.

**Ownership:** segment, bets and their order belong to `product-strategy`. How
to run interviews, usability tests and surveys belongs to `ux-research`; public
evidence at scale to `market-mining`. Whether an AI feature is worth building,
and how to design it, belongs to `ai-product-manager`. A/B tests on something
already built belong to `experimentation`; price tests to `pricing`; metric
definitions and data checks to `product-analytics`. A cross-functional plan
from validation to launch belongs to `plan-initiative`. This skill owns the
opportunity map, the comparison, the assumption list, the discovery tests and
the discovery log.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Guardrails

- **Humans approve anything that reaches real people.** Showing a fake door,
  publishing a landing page, running ads, emailing customers, taking
  pre-orders or running a concierge service each need explicit approval from a
  person in this conversation. Prepare the test card; a person launches it.
- **No deception that costs people.** A fake door tells the person, right after
  the click, that the feature is not ready and offers a way to hear when it is.
  Never take a payment for something that does not exist; a pre-order is
  refundable and says so. Wizard of Oz handles real data under the same privacy
  rules as the product.
- **Problems before solutions.** An opportunity is written from the customer's
  side ("I lose my place when I switch devices"), never as a feature ("add
  sync"). A request for a feature is evidence of a problem, not the problem.
- **Thresholds before data.** Continue and kill thresholds are written and
  approved before a test runs. A result read against a threshold set
  afterwards is an opinion.
- **Label numbers.** Use the user's data with source, n and date, or label
  examples as fictional (Acme Learning, an imaginary learning app). Opinions
  and requests are counted and quoted, not paraphrased into consensus.
- **The project's conventions win.** If `CLAUDE.md`, `AGENTS.md` or a product
  doc defines segments, scoring or a discovery process, follow it.

## Step 0: Which question is this?

| The user has or asks | Go to |
|---|---|
| A goal and a pile of evidence: "what should we build next?" | Step 1 to Step 7 |
| A list of problems or requests: "which one first?" | Step 2 and Step 3 |
| One idea: "should we build this?", "how do we validate it?" | Step 4 to Step 7 |
| A test result: "did it work?" | Step 7 |

Ask in one message for what is missing: the bet or goal this serves, the
target segment, the evidence (research notes, tickets, sales notes, usage
data, public posts), the constraints (time, team, budget) and the date by which
a decision is needed. Read what is in the repository first.

## Step 1: Frame the outcome

Write one sentence: *which customer outcome, for which segment, moves which
metric, by when.* For example: more adult learners still studying in week 4
(fictional). The outcome comes from a bet in `product-strategy`. If no bet or
metric exists, say so and offer to go there first; discovery without an
outcome turns into a list of good ideas.

## Step 2: Turn evidence into opportunities

An opportunity is an unmet need, pain or desire, in the customer's words, that
moving it would move the outcome.

1. Read every source and pull out **evidence atoms**: one observation, its
   source, who said or did it, n and date. Keep the literal quote.
2. Group atoms into opportunities. Write each as a customer statement with no
   solution in it. Merge duplicates; split statements that hide two problems.
3. Arrange them as a tree under the outcome: broad opportunities, then the
   narrower ones inside them. Solutions hang under opportunities, never at the
   top.
4. For each opportunity record who has it (segment), how often it happens,
   what it costs them now, and their **workaround**. A painful problem with no
   workaround is often a problem people have accepted, not one they will act
   on.
5. Mark thin evidence: one source, one loud customer, or only stated
   preference ("I would use") with no observed behavior.

Method, sources and the tree format: `references/opportunities.md`.

## Step 3: Size and compare, then choose one

Compare opportunities on a table, one column per factor, each with its source
or labelled as an estimate:

| Factor | Question |
|---|---|
| Reach | How many people in the target segment have it, per month? |
| Frequency and severity | How often, and what does it cost them (time, money, risk, giving up)? |
| Outcome link | If solved, how much could the outcome metric move, as a range? |
| Strategic fit | Does it advance the bet, for the segment the strategy chose? |
| Confidence | How good is the evidence: behavior beats stated preference, many sources beat one |

Do not multiply factors into one score: a single number hides which factor
carried it and invents precision the evidence lacks. Choose by a rule written
next to the table, for example: the largest reach × severity inside the target
segment with at least medium confidence; or, when confidence is low
everywhere, the opportunity where the cheapest test would raise confidence the
most. Choose one, at most two. Write the **not now** list with a reason for
each.

## Step 4: Generate several solutions

For the chosen opportunity, write at least three solutions that differ in
kind, not in detail. Include one that builds nothing new (content, a process,
a setting, a partner, a change to an existing flow). Comparing three stops the
first idea from becoming the plan by default. Note for each what it would
take to build and which part of the opportunity it leaves unsolved.

## Step 5: List the assumptions and pick the riskiest

For the leading solution (and the runner-up if close), write what must be true
for it to work, across four risks:

| Risk | Must be true that… |
|---|---|
| Value | the segment wants it enough to change what they do now |
| Usability | they can find it, understand it and use it without help |
| Feasibility | we can build it with our team, data and stack; for AI, at the quality and cost needed |
| Viability | it works for the business: pays back, is legal, can be supported, fits the brand |

Score each assumption on two axes: **importance** (if wrong, does the bet
fail?) and **evidence** (do we already know?). The riskiest is important with
little evidence. Value assumptions usually come first: a usable, feasible
product nobody wants is the most common failure. Test the riskiest one or two;
do not test what is already known.

## Step 6: Test the riskiest assumption

Pick the cheapest test that could prove the assumption **wrong**. Prefer what
people do over what they say: a click, a sign-up, time given, a pre-order, a
returned visit.

| Assumption | Cheapest tests, roughly in order of cost |
|---|---|
| Value, demand | Commitment interviews (ask for time, an introduction or a pilot, not opinions); fake door; landing page with a sign-up; pre-order or letter of intent; concierge (deliver it by hand); Wizard of Oz (a person behind a product-looking surface) |
| Usability | Clickable prototype with 5 people per round; first-click and task-success test |
| Feasibility | Technical spike; for AI, an offline eval on 30–100 real examples (`llm-evals`); a cost estimate per use |
| Viability | Unit-cost model; price probe (`pricing`); legal and support review (`legal-terms`) |

Before it runs, write the **test card**: assumption, method, audience, sample
or duration, metric, **continue threshold**, **kill threshold**, the zone in
between and what it triggers, cost, owner and the approval needed. Counts
beat percentages at small n: "at least 8 of 20 ask to keep using it". Small
tests are directional; say so. Methods, sample sizes and the ethics of each:
`references/tests.md`.

## Step 7: Decide and log

Read the result against the thresholds on the card, not against hope.

- **Continue:** the assumption held. Test the next riskiest, or hand off:
  an AI feature to `ai-product-manager`; flows to `ux-designer`; a
  cross-functional launch to `plan-initiative`. After build, the effect on the
  outcome is measured with `experimentation`.
- **Pivot:** the opportunity holds but the solution did not. Go back to
  Step 4 with what was learned.
- **Drop:** the opportunity was weaker than the evidence suggested. Go back
  to Step 3 and record why.
- **Inconclusive:** the result landed between the thresholds. Say what a
  sharper test would be; do not round it up to continue.

Record every test, including dropped ideas, in the **discovery log**: date,
opportunity, assumption, method, n, result, decision and who decided. The log
stops the team from re-testing what it already learned. Templates for the
opportunity table, assumption board, test card and log, with a worked example:
`references/templates.md`.

## Answer format

Lead with the decision or the recommended next test, then the table that
supports it, then at most three caveats (thin evidence, small sample, what is
not known). Write in the user's language.

## Checklist

- [ ] Outcome and segment written, tied to a bet
- [ ] Opportunities written as customer problems, each with evidence and source
- [ ] Comparison table with sources; choice made by a stated rule; not-now list
- [ ] Three or more solutions, one that builds nothing new
- [ ] Assumptions across value, usability, feasibility, viability; riskiest named
- [ ] Test card with continue and kill thresholds written before the test
- [ ] Human approval for anything that reaches real people
- [ ] Decision and result in the discovery log

<!-- provenance: written from the author's own product-discovery practice for this repository, 2026-12-23 -->
