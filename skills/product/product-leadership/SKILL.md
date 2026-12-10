---
name: product-leadership
description: Product leadership at Director, VP and CPO level. Six modules: decision rights (impact x reversibility, who decides and who is consulted, escalation, decision logs), outcome roadmaps and OKRs (metric trees, OKR quality bar and failure modes, quarterly post-mortems), org design for product teams (outcome vs feature teams, reorgs, hiring and promotion), operating cadence (weekly, monthly and quarterly reviews), influencing executives and boards (trust, clear asks, pre-reads), and developing product managers (root-cause feedback, capability reviews, underperformance). Use when writing or reviewing quarterly goals or a roadmap, deciding who should make a decision or how fast, designing or reorganizing product teams, setting up review rituals, preparing an executive or board conversation where you need something, resolving a cross-functional standoff, or giving a PM feedback on being "more strategic".
version: 1.0.0
license: MIT
---

# Product Leadership

Moving from senior PM to product leader is not a steeper stretch of the same climb. It is a different terrain. A PM creates impact through product work and outcomes. A leader creates impact through the **capacity of the team**: the people, the structure they sit in, the goals they chase, and the decisions they are allowed to make.

The shift in one line: **from optimizing your own output to optimizing the team's collective output.**

Leaders who keep working at the outcome level drift into a predictable loop: take over important work because "I'd do it better" → spend every hour firefighting → never grow the team's capacity → fall back to short-term outcomes. Each module below is a way out of that loop.

**Ownership.** Strategy content (segment, problem, value pillars, moat, expansion) belongs to `product-strategy`. Pitch structure and rehearsal belong to `strategic-storytelling`. Metric definitions and metric trees belong to `product-analytics`; reading cohort curves belongs to `retention`; unit economics belong to `saas-metrics-and-bizops`. Single-initiative planning belongs to `plan-initiative`. This skill decides **how the organization chooses, commits, decides and follows through**.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Read any org and planning context available (strategy one-pager, org chart or team charters, current OKRs or goals, last quarter's review, planning calendar). Otherwise ask:

1. Your role and scope (how many teams and PMs, who you report to)
2. Company stage and how planning works today
3. The specific situation: a decision, a goal set, a reorg, a review, an exec ask, a person
4. What a good outcome looks like and by when

Never name or assess real people in outputs that will be shared. Refer to roles ("PM on the onboarding team") unless the user explicitly asks otherwise.

## Step 1: Route to a module

Read only the module the question needs. When a question crosses two modules, open both.

| If the question is about… | Module | Read |
|---|---|---|
| Who decides, how fast, how much effort; disagreement; escalation; recording why | Decision rights | `references/decision-rights.md` |
| Picking the metric to chase, building the roadmap, writing or reviewing OKRs, the quarterly post-mortem | Roadmaps and OKRs | `references/roadmaps-and-okrs.md` |
| How teams are defined, a reorg, skill gaps in the team, hiring, promotion | Org design | `references/org-design.md` |
| Weekly status, monthly reviews, business reviews, a team that is slipping | Operating cadence | `references/operating-cadence.md` |
| An exec or board conversation where you need a decision, resources or support | Executive influence | `references/executive-influence.md` |
| Assessing a PM, giving feedback, development plans, underperformance, where to spend your own time | Developing people | `references/developing-people.md` |

## Step 2: Choose your style on purpose

No single leadership style survives product work, because every problem is different.

| | Directive | Supportive |
|---|---|---|
| What it is | Sets the goal and the path | Builds understanding, trust and ownership; lets the team find the path |
| Risk / return | Low risk, low ceiling (capped by the leader's own capacity) | Higher risk, higher return |
| Fails when | Overused with strong PMs: they stop thinking and wait for instructions | Overused with struggling PMs: time keeps flowing to someone not improving |

A leader who reacts case by case without a deliberate style gets the worst of both: low return and high risk. Decide the style per situation and say it out loud ("I'm going to be prescriptive on this one for the next three weeks, here's why").

The same tension appears in three directions: **down** (your team), **across** (peer functions), **up** (executives). Too supportive down → unaligned busywork; too directive down → a team that never learns. Too supportive across → endless compromise; too directive across → peers stop trusting you. Too supportive up → you never ask for what the team needs; too directive up → an adversarial relationship with leadership.

## Step 3: Core rules (apply in every module)

**Decisions**
- Classify a decision by **impact** and **reversibility** before deciding how much effort it deserves. For high-impact irreversible decisions, look hard for a reversible version first.
- Name who **decides**, who **shapes** it with you, who **advises**, and who is **informed**. One decider, always.
- Involvement is not consensus. Disagree-and-commit is the norm, and it only works when you say when the decision will be revisited.
- Avoid compromise by configuration: when two teams can't agree and the answer becomes "make it a setting", the org chart has shipped to the customer.

**Goals and roadmap**
- Pick the target metric from a metric tree and evidence, not intuition.
- Generate objectives from four sources: strategy, vision, customers, business. Overweighting any one source has a known failure mode.
- Use scoring formulas (impact × confidence ÷ effort, the repo convention in `conversion-optimization`, or votes) only *inside* objectives already chosen. Applied to the whole backlog they always favor safe, incremental work.
- Every key result set mixes **outcomes** (did it matter?) with **deliverables** (did it ship?), and separates **must-hit commitments** from **stretch**.
- Add a short context paragraph to every objective: why now, what we learned, what failed before.
- Roadmap first, goals second. Socialize up (leadership) before across (peer teams).
- Score goals honestly and never tie the score to compensation or performance ratings.

**Org**
- The vacation test: if leadership disappeared for a year and every team did exactly what it was chartered for, would the strategy advance? If not, the design, not the people, is the first suspect.
- Reorganize only to align structure with strategy, on a predictable cadence, and announce within days of deciding.
- Promotion changes team composition; it is not a reward.

**Cadence**
- Weekly status is async, standardized and honest (confidence colors that can go from green to yellow, progress that can go backwards).
- Monthly reviews are about learning, not status.
- Quarterly business reviews spend most of the time on what was learned and what comes next, not on a recap of work done.

**Upward**
- Executives allocate scarce resources to the leaders they trust to turn them into impact. Trust = track record of predicting and delivering + alignment with what the exec cares about.
- Name the type of ask at the start: decision, resources, action, input, or alignment.
- Bring the right context, not more context.

## Step 4: Produce the deliverable

Each module ends with templates. Common outputs:

| Deliverable | Module |
|---|---|
| Decision brief and decision log entry | decision-rights |
| Quarterly objectives with context, commitments and planned work; OKR review notes; post-mortem | roadmaps-and-okrs |
| Org design options memo; reorg communication plan; talent plan | org-design |
| Weekly status format; monthly and quarterly agendas; intervention plan | operating-cadence |
| Exec ask one-pager; board pre-read outline | executive-influence |
| Capability review; development plan; performance plan | developing-people |

Write in the user's language. Label example numbers as fictional unless they come from the user's data.

## Human checkpoint (required)

Stop and get the owner's explicit approval before any of these leaves the conversation:

- Material for an executive team, board or investors
- Anything announcing or implying a reorg, role change, promotion, performance plan or exit
- Goals or decisions that commit another team's capacity
- Written feedback or assessments about a named person

Show the draft, list what is sensitive (people, numbers, unreleased plans), and wait. Never send, post or file on your own. People decisions (performance plans, exits, promotions) stay with the human leader and their HR partner; this skill drafts and structures, it does not decide.

## Pitfalls

- Treating a structure problem as a people problem, or changing strategy every quarter to avoid a reorg (strategy thrash).
- Goals written as task lists; all deliverables, no outcomes.
- A "facilitator" PM model where only the PM is held accountable when goals are missed.
- Status reports where everything is green until the last two weeks.
- Asking an executive for a decision while they think they're being kept informed.
- Spending most of your time on the lowest performer while the strongest ones plateau.
- Staying in deep, hands-on mode long after the crisis that justified it.

<!-- provenance: written from the author's own product-practice notes, 2026-11-30 -->
