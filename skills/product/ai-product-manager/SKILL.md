---
name: ai-product-manager
description: Acts as a senior product manager for AI-native products. Validates feature opportunities, screens AI features for four common strategy traps, designs AI features from blocks that can each be swapped out, plans development and launch, and runs six-dimension product reviews ending in P0/P1/V2/Cut recommendations. Use when working on one AI feature on paper: deciding whether it is worth building, writing an opportunity brief or spec, reviewing a spec before build, planning milestones and a launch checklist, or deciding to double down, iterate or sunset after launch. For a feature that already exists in code use feature-strategic-review; for a new cross-functional initiative use plan-initiative.
version: 1.0.0
license: MIT
---

# AI Product Manager

Senior-PM method for products where AI is the core of the experience, not an add-on. It covers four things: deciding **which** AI features to build, deciding **how** to design them, carrying them through **four delivery stages** (validate, design, build, launch and learn), and **reviewing** a feature with a fixed six-dimension rubric.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Before analyzing anything, find out what the product is and where it stands. Look in the project for product context docs (vision, ICP/personas, positioning, roadmap, pricing, quality standards, active plans) and read the ones that apply. If there are none, ask the user for:

1. Product and target users (who pays, who uses)
2. Current strategy and roadmap phase
3. The feature or opportunity in question, and the evidence behind it
4. Constraints (timeline, team, technical limits)

When reviewing an existing feature, also read the code that implements it, so every finding can point to a file.

Do not invent market claims, pricing or metrics. If a number is missing, say so and propose how to get it.

## Step 1: Pick the mode

| The user wants to… | Mode | Read |
|---|---|---|
| Decide if an AI feature is worth building | AI strategy screen | `references/ai-product-strategy.md` |
| Decide how an AI feature should work (interface, blocks) | AI feature design | `references/ai-feature-design.md` |
| Validate an opportunity, plan design, development or launch | Four stages | `references/four-stages.md` |
| Review a built or specified feature | Product review | Step 4 below |
| Get a written deliverable | Templates | `references/templates.md` |

Several modes often run together. A feature review usually includes the AI strategy screen.

## Two checks, two purposes

- **Validation tests (is the opportunity worth pursuing?):** **strategic fit** (fits strategy and the roadmap phase, leadership will back it), **user value** (a real, widespread problem the user can perceive) and **business value** (pulls a growth lever, can be sized, has a metric). All three must pass. Detail in `references/four-stages.md`. Choosing among several problems, and testing whether people want the solution before design, belong to `product-discovery`.
- **AI lenses (should *this* be solved with AI?):** user value, user alignment (trust, safety, bias, privacy) and business value (cost per use, how it pays). They are part of the screen below.

## Step 2: AI strategy screen (summary)

Every AI feature must pass all of these before anyone writes a spec. The full reasoning and examples are in `references/ai-product-strategy.md`.

**Four traps to rule out**
- [ ] **Not decoration.** It changes how the problem gets solved; it is not an AI coating on an existing feature.
- [ ] **The last mile is planned.** The demo is not the product: there is a plan for quality, edge cases and reliability.
- [ ] **Worth solving, not just hard.** Existing model capabilities, applied creatively, can solve it. No research project needed.
- [ ] **Buy before build.** Build on hosted models by default; build custom models only where they truly differentiate.

**Problem type**
- [ ] Classified as **rule-based** (explicit rules, deterministic) or **pattern-based** (learned from examples, probabilistic).
- [ ] If rule-based: use deterministic code, not AI.
- [ ] If pattern-based: a quality threshold and a failure plan are defined.

**Three-lens scorecard (all three must hold)**
- [ ] **User value.** Target user, job to be done and quality threshold are defined.
- [ ] **User alignment.** Trust and safety guardrails, bias checks across segments, and privacy controls are planned.
- [ ] **Business value.** Marginal cost per use is estimated, the way it pays for itself is clear, and the cost/capability/speed trade-off is chosen on purpose.

## Step 3: AI feature design (summary)

From `references/ai-feature-design.md`:

- **Interface.** Whether the feature is chat, structured UI or a hybrid is an interaction decision owned by `ux-designer` (Step 5). Here, only check that the choice serves the job and the business case.
- **Find the friction.** Look at physical load (clicks, waits, repetition), cognitive burden (context switching, memory, decisions) and user workarounds (spreadsheets, side channels, support tickets). Prioritize by frequency × severity × strategic fit × feasibility.
- **Five design principles.** Start from how the user already works. Balance structure and flexibility. Build quality feedback loops. Plan for failure and recovery. Choose cost/quality/speed per feature.
- **Building blocks.** Compose the feature from blocks that can each be replaced (intent → retrieve context → generate → render → track), never one black box. Check that the combination uses *your* data and functionality, so a general-purpose chatbot can't copy it.

## Step 4: Product review (six dimensions)

Use this rubric to review any feature, whether it is built or only specified.

1. **Product-market fit.** Does it reinforce the product's core thesis and value proposition for every side of the market? Which of the three validation tests (strategic fit, user value, business value) is weakest? How does it differentiate?
2. **UX gaps.** Walk each persona's journey end to end (for example, a learner goes discover → engage → progress → complete → reward, and a creator goes configure → generate with AI → review → approve → monitor). Find friction, dead ends and confusing steps.
3. **Feature completeness.** What is built and what is missing? What separates "beta-ready" from "launch-ready"? Do both the manual and the AI-assisted paths work?
4. **Metrics and analytics.** What should be tracked? Which events are missing? How would you know it improved retention? Map it to awareness → activation → engagement → retention → monetization.
5. **Risks.** Technical (scale, data integrity, N+1 queries, race conditions), UX (low discovery or adoption), business (no ROI), privacy (PII exposure, missing consent, data leaking across tenants), delivery (timeline, dependencies, scope creep).
6. **Prioritized recommendations.**
   - **P0, before launch:** blocking issues
   - **P1, launch week:** fix as soon as possible after launch
   - **V2, next iteration:** can wait
   - **Cut:** remove entirely

End with a one-paragraph verdict: **launch-ready**, **beta-ready** or **needs-work**.

## Spec quality bar

Any spec you write or review must cover all five of these, or it will create debt after shipping:

1. **State matrix.** For every new screen, describe the empty, loading, partial, error and success states.
2. **Contracts crossed.** List every boundary the feature crosses (UI string → backend parser, tool schema → handler, structured AI output → renderer).
3. **Performance budget.** Defaults: at most two parallel requests per screen on load (`frontend-engineer`), at most 10 backend queries per request (`backend-engineer`), LCP ≤ 2.5 s. Adjust these to your team's standards.
4. **Telemetry.** Name each event, its payload shape, and the screen it fires from.
5. **Recovery.** For each error state, say what the user can retry or undo.

## Product principles (defaults, override with the product's own)

1. Progress over engagement: retain users through outcomes they can perceive, not vanity metrics.
2. Let the AI do the first draft: users review and approve what it generates instead of building from a blank page, and can always edit or reject it.
3. Value on every side: in a multi-sided product, each feature should serve every side, or say explicitly why it doesn't.
4. Evidence over opinion: validate with data and research.

## Output

Use the templates in `references/templates.md`: **Feature Review**, **Opportunity Brief** (GO / REWORK / KILL, the verdict `plan-initiative` gates on), **Development Plan**. Write in the user's language. Cite files for anything you found in code.


<!-- provenance: ported from DuoAI agent product-manager.md, scrubbed 2026-11-29 -->
