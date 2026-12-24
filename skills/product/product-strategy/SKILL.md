---
name: product-strategy
description: Builds and pressure-tests a product strategy end to end. Diagnoses the current position with evidence, chooses where to play (a narrowed target segment) and how to win (reframed problem, value pillars, differentiation against direct, indirect and adjacent alternatives), names the sources of defensibility, sequences bets, evaluates expansion into a new segment, new product or new geography, writes the strategy as a one-page narrative, and translates it into roadmap objectives. Use when writing or refreshing a product strategy, when someone calls an initiative "strategic" without saying why, when checking whether a feature is aligned beyond the surface, when deciding who the product is really for, when asking where to grow next, or when a roadmap feels like a list with no thesis behind it.
version: 1.0.0
license: MIT
---

# Product Strategy

A product strategy is the plan for how a product wins in the market it chooses to play in. Most teams can recite theirs in one sentence and still approve work that quietly contradicts it, or starve work that strongly supports it. This skill makes the strategy explicit enough that every initiative can be tested against it, and short enough that people actually read it.

It covers seven moves, in order: **diagnose → choose where to play → choose how to win → name the moat → sequence the bets → decide on expansion → write it down and turn it into a roadmap.**

**Ownership.** Acquisition loops and channel mechanics belong to `growth-model`. Pricing, packaging and value metric belong to `monetization-strategy`. Market sizing and unit economics belong to `saas-metrics-and-bizops`. External positioning statements belong to `positioning-and-messaging`. Pitching the strategy to a room belongs to `strategic-storytelling`. Outcome roadmaps, OKRs, decision rights and operating cadence belong to `product-leadership`. Link to those skills; don't redo their work here.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Read whatever product context exists in the project (vision, ICP or personas, positioning, pricing, metrics, research, current roadmap). If there is none, ask for:

1. The product, who pays and who uses it, and the company stage (pre-fit, scaling, mature)
2. What the team believes the strategy is today, in their own words
3. The evidence available: retention by segment, research, win/loss notes, usage data
4. The decision this work must inform (annual plan, a big bet, an expansion question, a disputed initiative)

Never invent market numbers, competitor facts or customer quotes. When a number is missing, write it as an open question with the cheapest way to get it.

## Step 1: Pick the mode

| The user wants to… | Mode | Read |
|---|---|---|
| Understand where the product stands today | Diagnose | `references/diagnosis-and-choices.md` §1 |
| Decide who the product is for and why it wins | Where to play / how to win | `references/diagnosis-and-choices.md` §2–§5 |
| Know what protects the position over time | Defensibility | `references/defensibility.md` |
| Choose the order of big bets | Sequencing | Step 6 below |
| Grow beyond the core (segment, product, geography) | Expansion | `references/expansion.md` |
| Get a one-pager or a roadmap out of it | Narrative and roadmap | `references/narrative-and-roadmap.md` |
| Test one initiative against the strategy | Depth test | Step 4 below |

A full strategy refresh runs every mode. A disputed initiative usually needs only the depth test.

## Step 2: Diagnose the current position

Before choosing anything, describe where the product actually is. Work from evidence, not ambition.

- **Who retains.** Cut retention and activation by segment, role, use case and acquisition source. The segment the team talks about and the segment that actually sticks are often different.
- **Which job it is hired for.** Which use cases drive repeat usage, and which are one-off.
- **What users would do without it.** The real alternatives, including "do nothing", spreadsheets, a general-purpose tool or hiring someone.
- **Where the value is under-delivered.** Pillars of the value proposition that users adopt but that don't predict retention, or that predict retention but few users discover.
- **What the business model can afford.** Revenue per paying account sets the channels and service levels you can sustain (detail in `monetization-strategy` and `saas-metrics-and-bizops`).
- **Health of the core.** Is the core still leaking (early retention unstable, growth flat)? A leaking core changes every later choice.

Output: a one-page diagnosis with each claim tagged **measured**, **inferred** or **assumed**. The full checklist is in `references/diagnosis-and-choices.md` §1.

## Step 3: Where to play and how to win

Make five linked choices. Changing the first one changes all the others, so settle them in order. Details and worked examples are in `references/diagnosis-and-choices.md`.

1. **Target segment.** Start from the broadest plausible market and narrow in rings (use case, role, demographics or firmographics, behavior). Each ring needs a written reason backed by data, not preference. Narrowing means *prioritizing development for* a group, not turning anyone away.
2. **Problem, reframed.** Go past the immediate request to the end result the person wants, the motivation behind it, and the gaps in every current alternative. Rewrite the problem at the level where all alternatives fail at once.
3. **Value pillars.** Break the value proposition into 3–5 benefits, written as benefits rather than features. Test: could these be the subheads under the headline of an ideal homepage?
4. **Differentiation.** Map the whole field in three rings: direct competitors, indirect alternatives (what people do with no product), and adjacent players building toward your value from another market. Name the one attribute the field cannot easily copy.
5. **Channel and model fit.** Check that the product is shaped for its main acquisition channel and for its revenue band. A product sold through paid ads needs a very short time to value; a low-price product needs built-in exposure to non-users. Hand the mechanics to `growth-model` and `monetization-strategy`.

## Step 4: The depth test (use before approving any initiative)

Every initiative passes a surface question easily. The useful question is the deep one: does it make the strategy *more true*, not just "is it in the same area"?

| Choice | Surface question | Deep question |
|---|---|---|
| Target segment | Does it serve our users? | Does it serve the *prioritized* segment, or the occasional visitor? |
| Problem | Is it related to the job? | Does it close the gap that every alternative leaves open? |
| Value pillars | Does it touch a pillar? | Does it strengthen the pillar that drives retention, or just the most-used one? |
| Differentiation | Is it better than the direct competitor? | Could an adjacent general-purpose tool do this just as well? If yes, why would anyone pick us? |
| Defensibility | Is it a good feature? | Does it deepen a moat (data, network, switching cost), or is it easy to copy? |
| Channel and model | Does it drive signups or revenue? | Does it shorten time to value for the main channel, or expose the product to non-users? |

If an initiative fails every deep question, it is aligned on the surface only. Say so plainly and ask which choice it is meant to advance. "It's strategic" without naming the choice is not an argument.

## Step 5: Name the sources of defensibility

Value proposition says **what** you deliver. Defensibility says **why the position survives** once others notice. Check each source and rate it as present, emerging or absent:

- **Proprietary data** that improves the product with use and that a competitor cannot rent
- **Network effects** (direct, cross-side or data network effects)
- **Switching costs** (workflow embedding, stored history, integrations, team habits)
- **Scale economies** in cost to serve or distribution
- **Brand and trust** in a category where mistakes are costly
- **Counter-positioning**: a model incumbents can't copy without hurting their own business

Rule: the underlying technology is rarely the moat when anyone can rent the same capability. The combination of commodity capability with your own data, workflow or distribution usually is. Full method and the "copy test" are in `references/defensibility.md`.

## Step 6: Sequence the bets

Strategy is also an order of operations. Sequence big bets by these rules:

1. **Core before expansion.** Don't expand to escape a leaking core. Stabilize early retention first.
2. **One rung at a time.** A typical climb: win the core segment → grow it → add acquisition channels → move up-market or to a new segment → add product lines. Skipping a rung (for example selling to larger customers with only one channel) gets paid for later.
3. **Unlockers early.** A low-impact bet that unblocks several high-impact ones goes first.
4. **Reversible before irreversible.** When two bets compete, run the cheaper, reversible one to buy evidence for the expensive one. Inside a chosen bet, `product-discovery` picks the problem and tests the riskiest assumption.
5. **Alternate product and market moves.** Changing what you sell and who you sell to at the same time stacks two risks.
6. **Say what you're not doing.** Each bet needs an explicit "not now" list, or the sequence collapses into "everything at once".

Write each bet as: *bet, which strategic choice it advances, evidence for it, what would kill it, what it unlocks, earliest review date.* Template in `references/narrative-and-roadmap.md`.

## Step 7: Expansion (summary)

Use this when the question is where to grow beyond the current offer: a new buyer, a new geography, a new product for the same buyer, or both. Full method in `references/expansion.md`.

- **Three directions.** New market with the same product, new product for the same market, or both at once (diversification, the hardest because the risks stack).
- **Three kinds of use case.** Adapted (same job in a new place, a new delivery form, or unbundled), complementary (a neighboring job that reinforces the current value), or new (unrelated job).
- **Market attractiveness** relative to today's market: size, growth rate, competitive density.
- **Readiness of the core.** Technical slack, a dedicated team, and the data to measure the new bet. Three yeses or wait.
- **Fit × evidence.** High overlap with what you already have plus validated demand → build. Low overlap but validated → buy or partner. High overlap but unvalidated → run a cheap test or fund it separately. Low and unvalidated → avoid.

Judge a new bet's first quarter on adoption, activation and early retention, not on the core's KPIs.

## Step 8: Write it down, then turn it into a roadmap

Keep two versions. Details and templates are in `references/narrative-and-roadmap.md`.

- **Working map**: the full reasoning (each narrowing ring with its rationale, the problem derivation, the whole competitive field, evidence tags). Used to think and to defend.
- **Shareable one-pager**: only the destination. Who we serve, the problem we solve, 3–5 value pillars, what makes us hard to copy, how we reach and charge, the next 2–4 bets, and what we are explicitly not doing.

Then translate: each strategic choice yields candidate objectives ("which pillar are we under-delivering?", "how do we reinforce the moat?", "what does the next ring need?"). Those objectives, not a feature list, are the input to the outcome roadmap in `product-leadership` (`references/roadmaps-and-okrs.md`).

## Human checkpoint (required)

Before the strategy, one-pager or any expansion recommendation leaves the immediate team (sent to leadership, a board, investors, partners, customers, or posted company-wide):

1. Show the owner the draft with every claim tagged measured / inferred / assumed.
2. List the choices that imply saying no to a segment, a team's current work or a customer request.
3. List anything competitively sensitive (named competitors, internal numbers, unreleased plans).
4. Wait for explicit approval. Never send, post or publish on your own.

## Pitfalls

- **Confusing addressable market with target segment.** Too broad a target produces a product that solves nobody's problem well, and retention falls.
- **Stopping at the immediate problem.** A narrow problem statement produces incremental solutions.
- **A value proposition that is a feature list.** Then the roadmap can only improve features that already exist.
- **Differentiating only against the direct competitor.** The threat is usually the free indirect alternative or an adjacent general-purpose tool.
- **Mistaking value proposition for differentiation.** The first is what you deliver; the second is why it stays compelling when someone delivers something similar.
- **Changing two choices at once** without noticing that the first already changed the rest.
- **Sharing the working map.** The derivation builds your confidence; for everyone else it is noise.
- **Expanding to escape the core.** The clearest red flag in expansion.

## Deliverables

Templates are in `references/narrative-and-roadmap.md`: Position Diagnosis, Strategy Working Map, Strategy One-Pager, Bet Card, Expansion Assessment, Initiative Depth Test. Label every example number as fictional unless it comes from the user's data. Write in the user's language.

<!-- provenance: written from the author's own product-practice notes, 2026-11-30 -->
