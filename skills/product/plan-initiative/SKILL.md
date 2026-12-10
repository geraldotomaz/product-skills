---
name: plan-initiative
description: Plans a new initiative from idea to launch in up to eight phases with gates between them. The phases are validate, growth model, monetization, positioning, narrative, design and build, launch, and iterate. A GO / REWORK / KILL verdict after validation decides whether to continue, and everything is consolidated into one plan document. Use when a new initiative spans product, growth, pricing and go-to-market and the user says "plan this initiative", wants to take a feature or market expansion from zero to launch, wants a quick go / no-go across those functions, needs a full strategy without code, or wants an end-to-end plan through implementation.
version: 1.0.0
license: MIT
---

# Plan Initiative

This skill orchestrates the strategy skills in this repo into one plan with gates between phases. Each phase applies the method of the skill named next to it. If that skill is installed, follow it. If not, apply the summary given here.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Intake (ask before you start)

1. **What is the initiative?** A short description, for example "spaced-repetition practice" or "expansion into a new region".
2. **What phase is it in?** Ideation, validation, design, development or launch.
3. **How deep should this go?**
   - **Quick assessment:** phases 1–2. Is it worth pursuing?
   - **Full strategy:** phases 1–5. A complete strategic plan, no code.
   - **End to end:** all 8 phases, through implementation and iteration.

Then gather product context (vision, ICP, roadmap, pricing, metrics). If it doesn't exist, ask for it. Don't invent numbers.

## Phase 1: Validate (`ai-product-manager`)

- **Three tests:** strategic fit (vision, roadmap phase, leadership goals), user value (a real problem for which users, and what evidence), and business value (which growth lever, and how big).
- **AI strategy screen**, if the initiative involves AI: it isn't decoration, the last mile is planned, it's worth solving and not just hard, and you buy before you build.
- **AI feature design**, if it involves AI: the right interface (chat, structured or hybrid, per `ux-designer`), building blocks that can be improved independently, and the physical and cognitive load it removes.

**Output:** an Opportunity Brief with a verdict.

**Gate:**
- **KILL:** stop and explain why.
- **REWORK:** list what must change, then stop.
- **GO:** continue. Pause and confirm with the user before moving on, especially for longer depths.

## Phase 2: Growth model (`growth-model`)

- A use case canvas covering problem, persona, alternatives, why, and frequency
- Whether this changes the retention metric (cadence × value action × actor), and whether it should
- Whether it feeds an existing acquisition loop or creates a new one
- Habit loop design: a natural loop plus prompted triggers
- Engagement forecast: sessions per week, core actions per session, streaks

**Output:** a growth impact assessment with loop diagrams.

## Phase 3: Monetization (`monetization-strategy`)

- Effect on the value metric: does it change what customers pay for, or how much?
- Friction: where does it add or remove friction?
- Revenue: effect on breadth (number of customers) and depth (revenue per customer)
- Cost: marginal cost of inference, infrastructure and support
- Pricing: does a plan change, is there a new add-on, is there a usage limit?

**Output:** a monetization assessment with a revenue-impact estimate. Mark estimates as estimates.

*Phases 2 and 3 depend only on Phase 1, so run them in parallel when you can (for example, as parallel subagents).*

## Phase 4: Positioning (`positioning-and-messaging`)

- Positioning: audience, pain, alternatives, differentiators, and the lead
- For public launches, a creative brief: core message, proof pillars, guardrails
- A measurement plan: the journey, metrics per step, targets, timeframes
- Competitive context: how competitors handle this, and where the gap is

## Phase 5: Narrative (`strategic-storytelling`)

- The three gates: good for the company and customer, aligned with strategy, feasible
- The seven-beat arc: hook → context → insight → vision → proof → ask → close
- Audience: who has to buy in
- Stakeholder plan: who to align before the meeting, and how (build together, feedback, advice, pre-read)
- Format

*Phases 4 and 5 can run in parallel.*

## Phase 6: Design and build (`ai-product-manager`, stages 2–3)

- Design: set constraints, then explore. Narrow down by viability and feasibility. Prototype and test. Run a design review and update the PRD.
- Build: a cross-functional work map, milestones and estimates, and a risk plan.
- If code is involved, hand off to engineering: `backend-engineer` for the API and data model, `frontend-engineer` for the screens (both in the engineering extras), and `ai-code-review` before merge.

**Output:** an implementation plan with milestones, dependencies and risks. *This phase depends on all earlier phases.*

## Phase 7: Launch (`ai-product-manager` stage 4, plus `gtm-marketing-lead` and `seo-strategy-planner`)

- Pre-launch checklist, content plan, an SEO brief if the initiative is content-driven, and customer communications
- Launch: coordinate the teams and monitor in real time
- Post-launch: measure against the Phase 4 plan, run the experiment queue from Phase 2, and use the revenue analysis from Phase 3

**Approval gate:** publishing, sending, deploying or spending needs explicit human approval. This skill only produces the plan.

## Phase 8: Iterate

- A prioritized experiment queue (impact × confidence ÷ effort, `growth-model`)
- Revenue analysis, new vs repeat (`monetization-strategy`)
- Cohort and dimensional analysis (`saas-metrics-and-bizops`)
- A UX audit of the launched screens (`ux-designer`, `ui-designer`)

**Output:** a prioritized iteration backlog.

## Consolidate

Ask where to save the plan. The default is `plans/<initiative-name>.md`. Use this structure:

```markdown
# Initiative: [Name]
## Verdict: GO / REWORK / KILL
## 1. Opportunity Validation
## 2. Growth Model
## 3. Monetization Impact
## 4. Positioning & Narrative
## 5. Implementation Plan
## 6. Launch Plan
## 7. Experiment Queue
## Open questions and estimates to verify
```

Leave out the sections for phases that weren't run, and say that they were skipped.

<!-- provenance: ported from DuoAI command plan-initiative.md, scrubbed 2026-11-29 -->
