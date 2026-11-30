# Outcome roadmaps and OKRs

Read this when choosing the metric to chase, building a quarterly or annual roadmap, writing or reviewing OKRs, investigating a strange metric move, or when someone proposes prioritizing the whole backlog with a scoring formula or a vote.

Input: the strategy from `product-strategy` (segment, problem, pillars, moat, bets). Without it, the roadmap becomes a list. Examples use the fictional **Acme Learning**; all numbers are invented.

---

## 1. The chain

```
metric tree → evidence → target metric(s)
                              ↓
   four sources → objectives → initiatives → roadmap
                                                ↓
                       goals → execution → post-mortem
                                                ↑
                                   feeds back into the metric tree
```

Break a link and the familiar symptoms appear: a metric chosen by gut feel, a roadmap that doesn't add up to anything, goals that measure shipping instead of results.

## 2. Pick the metric that actually moves the outcome

**Three kinds of metric**

| Kind | What it is |
|---|---|
| Outcome | The top-level result tied to business value: revenue, new customers, active users in the period |
| Input | Anything that influences the outcome |
| Key input | The few inputs that influence the outcome most |

A dashboard with only outcomes shows symptoms, not causes. A dashboard with fifty inputs isn't focused: when one moves, ten move. The useful dashboard holds the outcome and its key inputs, nothing else.

**Build the metric tree.** Decompose the outcome until each leaf is something a team can act on.
- Revenue = paying accounts × revenue per account. Paying accounts = new + retained − lost. Lost = voluntary churn + involuntary churn (failed payments).
- New users = sum over channels of traffic × conversion.
- Active users = newly activated + still engaged − gone dormant + resurrected. Newly activated breaks into setup → first value → habit. Engaged breaks into **frequency** (how many sessions include the key action) × **intensity** (how many times per session); half the diagnosis usually hides in that split.

**Check the tree with data.** The tree is qualitative and can be wrong. Line up the outcome series and each input series over the same period and look at how strongly each moves with the outcome (correlation as a first screen, experiments or natural experiments to confirm).

| Pattern | Meaning | Response |
|---|---|---|
| Everything correlates about equally | The outcome is too broad | Pick a tighter outcome (e.g. day-30 retention instead of weekly actives) |
| Everything correlates weakly | The real driver isn't in the analysis | Widen the tree; include metrics that seemed irrelevant |
| Correlation without causation | A hidden variable moves both | Check whether the input moved while the outcome didn't; go back to the tree |

The third is the most dangerous. Classic case: a metric that is recorded *because* the user was active (e.g. a badge awarded per action) will always "predict" activity.

**When to investigate a metric.** When it differs from expectation over time (vs the same period last year) or across segments (a gap between two groups flips). Check the usual causes first: a product release on that date, a change in traffic mix, seasonality, a technical failure, **and a change in instrumentation or definition**.

**Where should the metric be?** Generic benchmarks mislead. Find a truly comparable product (similar price, audience and maturity) and compare against its numbers at the same age, not today's.

## 3. Generate objectives from four sources

**Why scoring and voting fail at the top level.** A reach × impact × confidence ÷ effort score always favors incremental work: high confidence, low effort. Big bets have low confidence and high effort, so they always lose. Voting has the same bias for psychological reasons: safe wins are safe for careers. Both evaluate items one by one, producing a roadmap where every item is defensible and the whole adds up to nothing: a thin layer of investment spread over everything.

**The four sources**

| Source | What it produces | Overweighting risk | Sign you overweighted |
|---|---|---|---|
| Strategy | Work that moves the strategic needle | Users feel unheard | Slow, unexpected metric decline |
| Vision | Real progress toward the future state | Underinvesting in the core | Big new bets while the core has obvious slack |
| Customers | Immediate engagement wins | No long-term differentiation, power-user bias, bloat | Impact per release falling release after release |
| Business | Fast incremental improvements | Underinvesting in what moves the needle | Features that raise a metric without creating value |

The customer source is the most dangerous precisely because conventional wisdom says to obsess over customers. Customers rarely push you toward your differentiation: it doesn't exist in the market yet, so they can't ask for it.

> *Acme example (fictional).* The most requested item is "more free practice questions on the basic plan." Granting it strengthens a pillar a free alternative already covers. The customer source approves what the strategy source rejects.

**The process**

1. **Agree the target metric with leadership.** Without this, execution and expectations drift apart quietly and explode at quarter end.
2. **Constrained brainstorm through the four sources.** Only objectives that move the target metric get in. Prompts:
   - Strategy: Is the current segment well served, and what does the next one need? Which value pillar is under-delivered? How do we reinforce the moat? How do we speed up the main channel? How do we realize the revenue model's fit pattern?
   - Vision: Which milestones does the vision name, and in what order?
   - Customers: What does the feedback system of record show, after filtering out the vocal minority, non-target users and requests for a specific suboptimal solution?
   - Business: What are the key inputs *of* the key input, one level down the tree?
3. **Prioritize objectives first, initiatives second.** Prefer objectives that come from more than one source; adjust for company stage; don't overweight any source; watch diminishing returns.

| Stage | Sources that weigh most |
|---|---|
| Before product-market fit | Customers and strategy |
| After fit, scaling | Business and strategy |
| After fit, mature | Strategy and vision |

An objective is sized so that 1–4 fit in a quarter. Breadth test: can you tell how the product improves just by reading it? Narrowness test: how many objectives of this size fit in a quarter?

Only **inside** chosen objectives is a scoring formula useful; its bias no longer matters once focus is set above it. Add qualitative factors: perishable opportunities, dependencies on other teams (assume more than twice the difficulty), sequencing (a low-impact item that unlocks others), and team interest.

Final layout: workstream × objective × initiatives by month and quarter. It looks like any roadmap; the content is different because it came by a different route.

## 4. OKR quality bar

**Outcome, not just output**

| Key result type | Example | Measures |
|---|---|---|
| Deliverable | "Ship the readiness score by July 31" | That the work went out (the minimum) |
| Outcome | "Raise 30-day retention of credential-seekers from 40% to 46% with the readiness score" | That the work mattered |

A team that measures only delivery becomes a feature factory: it celebrates launches and never learns whether they worked. Good goal sets mix both. The numeric forecast on outcome results is what creates learning, because at quarter end you compare forecast with reality.

Why teams avoid outcomes: forecasting is uncomfortable; missing a forecast in public needs psychological safety; and sometimes the outcome lands in a later quarter. The third is legitimate: use a leading input as a short-term proxy, or carry the result into the next quarter and record that delivery happened and measurement continues.

**Checklist for any goal set**
- [ ] Each objective has 1–2 sentences of context: what outcome we want this quarter, why it matters to the business, what we learned recently, what was tried before, how it fits the vision.
- [ ] 3–5 key results per objective, each objectively verifiable.
- [ ] Must-hit commitments are separated from stretch goals. Must-hit means 100% expected; stretch is added only once the team is on track.
- [ ] A mix of outcome and deliverable results; deliverables can be **think** (deepen understanding of a problem), **build** (prototype or MVP to learn) or **launch**. If there's no room for "think" inside the goals, thinking never happens.
- [ ] Results triangulate the objective (more than one proof point of progress).
- [ ] The team can explain the levers: how change X moves metric Y.
- [ ] Dependencies and resources needed from other teams or leadership are listed.
- [ ] A named owner for each objective.
- [ ] Planned work is listed but treated as fluid. All commitments done and none of the planned tasks is a win; all tasks done and no commitments is a failure.

## 5. Common OKR failure modes

| Failure | What happens | Fix |
|---|---|---|
| Not enough context | "Ship v2 successfully" + three metrics says nothing about why this version, what was learned, where it leads | Add the context paragraph |
| Probabilistic goals | "Aim for 60–70% attainment" lets teams pick which 70% to chase and drop what the company needed | Separate must-hit (100%) from stretch |
| Assumes the path is clear | Outcome-only goals hide the milestones the leader already knows are needed | Add deliverable commitments for known milestones |
| Task list in disguise | Every result is a deliverable | Add at least one outcome per objective |
| Sandbagging | Targets set low to guarantee green | Review for "aggressive but achievable" |
| All green every quarter | Ambition was too low | Make red acceptable and expected sometimes |
| Shared initiative, different goals | Two interdependent teams carry different targets for the same work | Same goal for both, written together |
| Goals before roadmap | Teams chase short-term goal hits | Roadmap first, goals second |
| Score tied to pay or ratings | Teams avoid big bets | Decouple scoring from performance and compensation |

Commitments may change mid-quarter when business priorities shift. Require a solid reason, a conversation with the leader, and broad communication.

## 6. The quarterly loop

| When | Step |
|---|---|
| 4–5 weeks before the quarter | Build the roadmap |
| 2–3 weeks before | Draft goals |
| Right after | Post-mortem of the previous quarter |
| Then | Update the drafts with what the post-mortem taught |
| Before start | Socialize: **up first, then across** |
| First 2 weeks | Launch |
| During | Reinforce and revise (see `operating-cadence.md`) |
| Last 2 weeks | Post-mortem |

Order matters: if you negotiate with peer teams before leadership agrees, leadership pushes back and the whole negotiation restarts. Up: what, **why each objective was chosen**, how it connects to strategy. Across: can you support this, does it match your plan, any effort concerns, and are we staffed to support what *you* need?

## 7. Post-mortem

Scoring: green ≥ 100%, yellow ≥ 70%, red < 70% (adjust thresholds to taste, keep them stable). Score never feeds ratings or pay.

Go objective by objective, looking for root cause:
- **Green**: which initiative drove it? Execution, good choice, or luck?
- **Red**: delay? reprioritization? shipped but outcome didn't come? forecast wrong while the initiative actually worked? not enough time to materialize?
- **Yellow**: what worked and what didn't?

Then: what changes in next quarter's goals, and did we learn something about any strategic choice that calls for refinement or a change of direction (feed back to `product-strategy`)?

Two outputs: scored goals with rationale, and an **initiative ledger** (initiative, forecast impact, actual impact). You won't have data for every initiative; three out of ten is already valuable.

## 8. Quarterly Objective template

```markdown
### Objective: <short title> — owner: <role>
**Context:** <1–2 sentences: desired outcome this quarter, why it matters, what we learned, what failed before>
**Strategy link:** <segment / problem / pillar / moat / channel / model / vision milestone>
**Must-hit commitments**
1. <outcome metric: from X to Y>
2. <deliverable: think / build / launch — by date>
3. ...
**Stretch:** <aspirational target, only once on track>
**Planned work (fluid):** ...
**Dependencies:** <team — what — by when>
**Shapes / advises / informed:** ...
```
