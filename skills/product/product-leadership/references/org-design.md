# Org design for product teams

Read this when deciding how teams are chartered, diagnosing why work "doesn't move", planning a reorg, finding skill gaps in the team, or planning hires and promotions.

Examples use the fictional **Acme Learning**; names are roles, not people.

---

## 1. The org chart is a strategy document

The org chart decides who reports to whom and who works on what, so it decides what each team will actually do. **Teams do what they are chartered to do.**

**The vacation test.** If leadership disappeared for a year and every team did exactly what it was chartered for, would the company advance its strategy? Yes → strategic priorities are written into the structure. No → expect slow decisions, poor agility and politics.

| Poor design feels like | Good design feels like |
|---|---|
| Decisions need many meetings and stakeholders | Decisions are made and communicated quickly |
| Planning bogs down in dependencies | Dependencies exist, make sense and work |
| Ownership is fuzzy; two teams fight over an area while another falls through the gap | Teams feel ownership and autonomy |
| Goals are hard to define, tasks hard to prioritize | Goals are evident, priorities clear |
| The top strategic priority has no team | The right priority is actually resourced |

Product suffers most from poor design because it depends on shared accountability across functions. And leaders rarely see design as the cause: they see missed goals, low morale and attrition, and treat the symptom by changing strategy or people.

This isn't only a CPO topic. Every time you split work among your reports, you are doing org design. And a PM seen as a low performer may be doing excellent work in an area that doesn't matter to the company; moved to an area that does, the same person can become a top performer.

> *Acme example (fictional).* The diagnosis says credential-readiness drives retention, yet the teams are "Catalog", "Payments" and "Mobile". No team owns readiness, so progress depends on someone remembering it. The vacation test fails.

## 2. Two design choices

**Accountability: features or outcomes?**

| | Feature teams | Outcome teams |
|---|---|---|
| Organized by | Product architecture (catalog, player, checkout) | Valuable outcomes (learner activation, team-plan expansion) |
| Trap 1 | The team must map its area to an outcome on its own; if it can't, a whole quarter goes to things that don't matter | Outcome set too high ("grow revenue") gives no strategic context and invites short-term wins at the cost of UX |
| Trap 2 | Hard to evaluate: no objective expectation, so "missed the goal" and "picked the wrong goal" look the same | Maintenance falls through the gap: nobody owns a shared surface and its debt grows |
| Needs | Extra leader attention on goal-setting | Leadership that knows which outcomes matter (works best after product-market fit) |

Feature teams are easy to set up and hard to get right; outcome teams are hard to set up and easier to get right.

**Collaboration: is the PM the owner or a facilitator?**

| | PM as owner | PM as facilitator |
|---|---|---|
| Who decides and answers | The PM, individually | Each function's lead, equally |
| Trap 1 | Accountable without authority: when decisions keep being overturned, the PM stops making opinionated calls | **Facilitator in name, but only the PM is held accountable** when goals are missed. The most common and most destructive trap |
| Trap 2 | PM becomes a dictator; the team disengages | Slow, compromise-driven decisions; needs an explicit fast-decision process |
| Trap 3 | — | Unequal resourcing: a dedicated PM facilitating leads who serve three other teams facilitates nothing |

**Four resulting models**

| Model | Optimized for | Works when | Success factors |
|---|---|---|---|
| Outcome owner | Fast, uncompromised decisions | The company knows its levers and work maps directly onto them | Truly back the PM's decisions; balance metrics with experience quality, in words and actions |
| Outcome facilitator | Collective wisdom of peers | Each function has a dedicated, equally accountable peer | Align each function's incentives to the team outcome; efficient disagreement resolution with a fast escalation path |
| Feature owner | Simple setup | High-agency PMs; outcomes unclear (pre-fit) or constantly shifting, so a good PM shouldn't marry one metric | PMs who can translate their area into outcomes; PMs empowered to say "this area isn't creating value" and a leader who listens |
| Feature facilitator | Craft and qualitative goals | Work doesn't link directly to business outcomes and culture carries the quality bar | Easiest to implement, hardest to get right: one step from outcomes and one step from efficient decisions |

The cost of not choosing: hovering in the middle puts the weight of poor design on the PM. Nobody is owner and facilitator at once; no team is accountable for features and outcomes at once. If you don't fit a quadrant cleanly, pick the nearest one, find the gaps in strategic alignment and role clarity, and close them. Mixing models across teams is fine if each choice is deliberate.

## 3. Cross-functional pods and the influence ladder

Grouping each function on its own builds functional camaraderie and no shared accountability: an assembly line where nobody cares what happens before or after their station. The common fix is a **cross-functional pod** layered over the functional org: the function owns leveling, reviews and pay (vertical); the pod creates horizontal accountability. Pods work with any of the four models.

When formal pods aren't on the table, push as far as your influence allows, from most to least impact:

| Approach | What it is | Influence needed |
|---|---|---|
| Formal pods | An official cross-functional layer | High: exec support and other function heads |
| Virtual pods | Working groups with a clear mandate around strategic questions, no reorg | High, but no reorg; useful right after a recent reorg |
| Manage across | Negotiate with a peer function a better mapping (e.g. pair one engineering lead with each PM) | Medium |
| Split work among your PMs | Beyond splitting by feature, make one PM the liaison to one engineering group and another to the other | Any leader, always possible |

Even the last option is worth doing.

## 4. Reorgs

**The only right reason:** to align structure with product strategy. Strategy lasts 1–2 years and should be reviewed yearly, so structure changes on that cadence too.

**Wrong reasons**

| Reason | Looks like | Why it's costly |
|---|---|---|
| Reorg as performance | A new senior leader restructures on arrival to show action | Signals the company is sick; morale and productivity drop |
| Giving scope to a new, expensive hire | Product reports to a new exec without product experience | Blurs accountability; worsens what was already weak |
| Balancing leaders' load | Moving teams so each leader has the same headcount | Only valid if design stays aligned with strategy; otherwise you pay elsewhere |

The opposite is also an error: avoiding a needed reorg and changing **strategy** instead, which creates slow, unnamed strategy thrash.

**Two things take the sting out:**
1. Agree in advance that structure is reviewed yearly with strategy. Predictability protects morale; surprise destroys it.
2. Execute in sequence, fast. Beyond a couple of days, uncertainty festers and people write their own story.

**Five steps**

| # | Step | What matters |
|---|---|---|
| 1 | Design with a small group | The affected leader and their manager. Strict confidentiality; at most ~2 days from decision to announcement |
| 2 | Two-level message | A high-level narrative for everyone (why this is right for the team, framed positively, e.g. "because it worked"), and a detailed explanation for each affected person (why this is right for you, where you sit now) |
| 3 | Pre-brief the essentials | 1:1s in the hours before the announcement with those heavily affected and with managers who will cascade |
| 4 | Announce | All-hands with the narrative; expect few questions in public |
| 5 | 1:1 with everyone else within 24 hours | Let them ask, give the detailed explanation, and energize them about the opportunity |

Coordinate with other functions. If the reorg affects only product, the message is how the two structures will interact.

**Human checkpoint:** reorg plans, names and messages never leave the conversation without the owner's approval.

## 5. Talent planning

Average leaders make talent decisions in isolation (someone leaves, backfill the same role). Good leaders use each opening to recruit the skill the team will need. Three inputs, five actions.

**Input 1: performance grid.** Instead of performance × potential, use **product performance** (shipping work that creates business impact) × **leadership performance** (getting things done through people), each rated off track / on track / exceeding.

| | Leadership off track | Leadership on track | Leadership exceeding |
|---|---|---|---|
| **Product exceeding** | Brilliant but hard to work with; rare expertise can mask the problem | Product-driven; promotion candidate | Sets the bar; ready for more scope on both axes |
| **Product on track** | Ships but doesn't coordinate; coach it, or it slides down | **Solid core**: not average, consistently meets a high bar; most of a good team sits here | People-driven; gives the leader direct leverage |
| **Product off track** | Below the bar for the role | Strong executor who can't yet create impactful product; make the line between project and product management explicit | Rallies everyone but doesn't build product that matters; PMs need both |

This grid is a private management tool, used to be honest with yourself and to calibrate with your manager and peers. It is not shared with the team.

Reading clusters: mostly solid core → strong team. Mostly top boxes → great team or generous ratings (get a second opinion). Mostly bottom boxes → a general problem or harsh ratings (same check). Heavy on product, light on leadership → invest in leadership. The reverse → invest in product craft.

**Input 2: trajectory.** Where will this person be in a year compared to today, on each axis: stable, declining or rising? Stable is fine on track; it's a problem off track (act quickly; leadership gaps get harder to fix with time). Declining means the scope exceeds current capacity. Rising means ready for more.

**Input 3: team capability coverage.** Individuals should be spiky; the team should be round. For each capability (see `developing-people.md` §2), count PMs who are on track or exceeding and divide by team size: < 30% critical gap, 30–60% gap, 60–80% medium, > 80% strong. On track and exceeding count the same on purpose: the question is where the team is blind, not how strong it is. In larger teams, compute by level band (ICs, managers, executives) to see *where* the gap must be filled. Capability gaps become blind spots, and blind spots stop you from anticipating the market.

**Five actions**

| Action | For whom |
|---|---|
| Resolve | Performance problems, or trajectory heading to the bottom box (see `developing-people.md` §5). Fast |
| Maintain | Usually the majority. Standard development, no special intervention |
| Invest | The most important part: high potential not yet ready for promotion, and former high performers slipping |
| Promote | Demonstrated capability, potential and track record, **and** a business need for the role |
| Hire | Skill or capacity gaps the team can't close internally, backfills included |

Team-level actions count too: ask a high-potential PM to run a workshop on the team's gap; it closes the gap and gives them a stretch leadership opportunity.

Revisit at least yearly with the strategy review, and when: someone in "maintain" starts slipping, a gap persists, a key leader leaves or is promoted, the team misses its goals, the company grows fast, or strategy changes materially.

## 6. Promotion

Promotion changes team composition. It's a design tool, not a reward (bonus, pay, equity and opportunities are the rewards).

Failures: promotion as a prize (empties the title and sets the person up to fail against what the title implies); inconsistent promotion (feels unfair, erodes credibility, hurts recruiting); promotion without a business need (the bigger role doesn't exist, so the person doesn't get the experience they wanted and leaves). Sometimes the honest move is helping someone find a bigger role elsewhere in or outside the company.

The system: define and share expectations per level; apply consistently (a practical bar: top-right area of the grid with stable or rising trajectory on both axes); calibrate with other product leaders **and** with partner functions.

After promotion: redo the capability review against the new level; replace "path to promotion" with success signals (credibility with senior leadership, specific outcomes) and warning signals (open roles that don't close, goals slipping, persistent team gaps). Spend more leader time in the following months.

## 7. Hiring

Hiring is the riskiest call a leader makes. Product roles are especially hard: amorphous, many capabilities, different shapes by company and by type of work.

Traps: ad hoc processes with uncalibrated interviewers; hiring only for the immediate need; thinking it ends at the offer.

**Standardized process**
1. **Assessment areas** with expectations by level and suggested questions. A good question is broad enough to show how the person decomposes a problem and specific enough to force concrete decisions. Weak candidates get lost in the breadth; strong ones narrow the focus, state assumptions and ask for missing data. You may emphasize an area to fill a team gap, applied equally to all candidates for that role.
2. **Stages with a purpose each.** Initial review → screen (anything short of an emphatic yes, move on; second screens rarely clarify) → first round (meets the company's general product bar, one interview per area; interviewers must not leave doubts for later) → final round (2–3 cross-functional interviews with criteria you provide, to guard against "fit" meaning "like me", plus a group presentation on a take-home prompt sent about a week ahead, 20–30 minutes plus real discussion, scaled to seniority, including senior roles).
3. **Fixed panel**, the same people from start to finish, each covering one area across all candidates.
4. **Debrief.** Four options only: strong hire, hire, no hire, strong no hire. Written feedback submitted ~24 hours before; debrief within 3 days; seniors and the hiring manager speak last; it's not a vote, the hiring manager decides. Concerns raised feed the onboarding plan.

**After the offer.** Closing is about how the role, the company and the manager move the candidate toward their goals: scope, resources, growth commitment. Onboarding: a list of people to meet in the first two weeks (including one or two senior leaders), a peer mentor and a leadership mentor, a product field guide (strategy, recent launches, key metrics, acronyms, release process, tools, spec and test archive), the list of important recurring meetings (leaving the new hire out of a key meeting is a painfully common mistake), and a social touchpoint, especially when remote.
