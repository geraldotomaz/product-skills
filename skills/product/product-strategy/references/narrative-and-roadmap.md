# Narrative, roadmap translation and templates

Read this when writing the strategy down, preparing it for an audience, or turning it into roadmap objectives. All examples use the fictional **Acme Learning**; every number is invented.

---

## 1. Two versions, two jobs

| | Working map | Shareable one-pager |
|---|---|---|
| Purpose | Think, debate, defend | Align people who need the destination, not the route |
| Contents | Each narrowing ring with its reason, the problem derivation, the full competitive field, evidence tags, open questions | Who we serve, the problem, value pillars, the hard-to-copy attribute, channel and model, next bets, what we're not doing |
| Audience | The strategy owners | The company, leadership, board (after the human checkpoint) |

Don't circulate the working map. The derivation builds the authors' confidence; for everyone else it buries the message.

## 2. Strategy One-Pager template

```markdown
# <Product> strategy, <period>

**In one sentence:** We win with <segment> by <how>, because <unique attribute>.

## Who we serve first
<innermost ring, one line> (and who we deliberately build for later)

## The problem we solve
<reframed problem statement>

## What we deliver
1. <pillar as a benefit>
2. ...
(3–5)

## Why it's hard to copy
<unique attribute + the moat sources it builds>

## How we reach and charge
<main channel and why the product fits it> · <revenue band and model fit>

## Next bets (in order)
1. <bet> — advances <choice>; review by <date>
2. ...

## Not doing now
- <thing> — because <reason>; revisit when <signal>

## What would change our mind
- <signal 1>
- <signal 2>
```

Keep it to one page. If it doesn't fit, a choice hasn't been made yet.

> *Acme one-sentence example:* "We win with professionals preparing for a credential by showing them exactly how ready they are and closing the gaps in the least time, because our calibrated question bank makes our readiness score more accurate than any general-purpose tool."

## 3. From strategy to roadmap

Strategy does not become a roadmap by listing features that sound aligned. Generate **objectives** from each choice, then hand them to the outcome-roadmap process in `product-leadership` (`references/roadmaps-and-okrs.md`).

| Strategic choice | Prompt that generates objectives | Read first |
|---|---|---|
| Target segment | Is the current ring well served? If so, what does the next ring need? | Retention and satisfaction of the current ring |
| Problem | Where do we still leave a gap that alternatives also leave? | Reframed problem |
| Value pillars | Which pillar are we under-delivering, or under-exposing? | Pillar table (adoption × retention) |
| Differentiation and moat | How do we reinforce the unique attribute? | Defensibility ratings |
| Channel fit | How do we shorten time to value for the main channel? | Activation by channel |
| Model fit | How do we realize the revenue band's fit pattern? | Revenue per account, exposure to non-users |
| Next bets | What milestone does the next bet need this quarter? | Bet cards |

Rules:
- An objective must name the choice it advances. If it advances none, it belongs to the "business as usual" bucket, not the strategy.
- Prefer objectives that advance more than one choice.
- Keep the "not doing" list visible next to the roadmap.
- Revisit the strategy once a year, or when a "what would change our mind" signal fires. Org design usually follows (see `product-leadership`, `references/org-design.md`).

## 4. Templates

### Position Diagnosis

```markdown
# Position diagnosis, <date>
| # | Finding | Tag (measured / inferred / assumed) | Source |
|---|---|---|---|
## Open questions that would most change the strategy
1. <question> — cheapest way to answer: <method>
```

### Strategy Working Map

```markdown
## Target rings
| Ring | Definition | Reason (with evidence) |
## Problem
Outcome · Motivation · Gaps per alternative · Reframed statement
## Value pillars
| Pillar | Delivered by | Adoption | Retention signal |
## Competitive field
| Ring | Players | Pillars they can attack | Pillars they can't |
Unique attribute: ...
## Defensibility
| Source | Present / emerging / absent | Evidence | Leading indicator |
## Channel and model fit
Main channel · fit requirement · gap
Revenue band · fit pattern · gap
```

### Bet Card

```markdown
**Bet:** ...
**Advances:** <segment / problem / pillar / moat / channel / model>
**Evidence for:** ...
**Kill criteria:** ...
**Unlocks:** ...
**Reversible?** yes/no — cheaper reversible version: ...
**Owner · review date:** ...
```

### Initiative Depth Test

```markdown
**Initiative:** ...
| Choice | Surface answer | Deep answer | Pass? |
|---|---|---|---|
| Segment | | | |
| Problem | | | |
| Pillars | | | |
| Differentiation | | | |
| Defensibility | | | |
| Channel and model | | | |
**Verdict:** deep fit / surface fit only / misaligned — which choice it should advance: ...
```

### Expansion Assessment

Use the table in `expansion.md` §7, plus the three gates (why, readiness, fit × evidence) written out for the top option.
