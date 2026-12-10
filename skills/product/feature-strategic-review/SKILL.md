---
name: feature-strategic-review
description: Runs a strategic review of an existing feature in several phases. It maps every layer of code the feature touches, then reviews it as a product (AI strategy screen plus a six-dimension review), for growth impact, for monetization impact and, where there are screens, for UX. Findings are combined into one document with P0/P1/V2/Cut recommendations and a launch-ready, beta-ready or needs-work verdict. Use when a feature already exists in code and the user asks to review it end to end, audit whether a built or shipped area is launch-ready, assess the growth or revenue impact of something already built, or get a cross-functional critique of a code area before investing more in it.
version: 1.0.0
license: MIT
---

# Feature Strategic Review

This skill coordinates a multi-lens review of a feature that already exists. Phases 2–4 are independent, so run them in parallel when you can (for example, as parallel subagents that each receive the Phase 1 file map). Phase 5 depends on Phase 1 finding UI, and Phase 6 combines everything.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Scope

Ask which feature or area to review, if it isn't clear. Read the project's product context docs if they exist (vision, ICP, metrics, pricing).

**When evidence is missing** (the code cannot be bounded, there are no tests, no analytics events or no product context), say so in the summary, list each gap with how to close it, and cap the verdict at **beta-ready** or **needs-work**: launch-ready needs evidence.

## Phase 1: Map the feature (read-only)

Explore the codebase and list every file the feature touches, layer by layer. Use the project's real directory layout. Don't assume one.

- Data models and migrations
- API endpoints and routing
- Background jobs and workers
- AI or chat integrations: prompts, tool schemas, handlers
- Frontend pages and components, including any components rendered from AI output
- API client functions
- Tests (backend and frontend)
- i18n strings
- Relevant design docs, plans or project notes

**Output:** a file map organized by layer: data → API → backend logic → frontend → tests. Don't change anything in this phase.

## Phase 2: Product review (`ai-product-manager`)

- **AI strategy screen:** is it decoration? Is the last mile handled? Is it worth solving or just hard? Buy or build?
- **AI feature design:** is chat the right interface, or would structured UI or a hybrid work better (`ux-designer` Step 5)? What load does it remove? Can its blocks be improved independently?
- **Six dimensions:** product-market fit · UX gaps (walk each persona's journey) · completeness (what is built vs what launch needs) · metrics and analytics · risks (technical, UX, business, privacy, delivery) · P0/P1/V2/Cut.

Cite file paths from Phase 1 for every finding that comes from code.

## Phase 3: Growth impact (`growth-model`)

- Does it serve the dominant use case, and which of the five elements does it touch?
- Does it move the retention metric?
- Does it strengthen the natural loop, enable prompted triggers, or create ambient cues?
- Does it feed an acquisition loop (viral, content, paid)?
- Engagement depth: sessions per week, core actions per session, streaks

## Phase 4: Monetization impact (`monetization-strategy`)

- Does it change what customers are willing to pay for?
- Does it add or remove friction in conversion or retention?
- Does it drive expansion or upgrades (effect on NDR)?
- Cost: inference and infrastructure cost, and which cost/capability/speed trade-off it implies

Keep this short if the feature has no monetization angle.

## Phase 5: UX review (only if there are user-facing screens)

Apply `ux-designer` (flows and states) and `ui-designer` (visual hierarchy and polish). If they are not installed, check:
- Copy clarity, layout and hierarchy, emphasis on the primary action, accessibility, and reward or feedback moments
- The message layers on key screens (feeling, reason, nudge, payoff)
- The state matrix for each screen: empty, loading, partial, error, success

**Output:** the top 3–5 UX issues, each with a specific fix.

Skip this phase for backend-only features.

## Phase 6: Synthesis

Ask where to save the review. The default is `reviews/<feature-name>-review.md`. Use this structure:

```markdown
# [Feature Name]: Strategic Review

## Summary
[One paragraph: launch-ready, beta-ready or needs-work]

## Product Review
[Six dimensions, with file references]

## Growth Impact
[Retention, engagement, acquisition loop effects]

## Monetization Impact
[Value metric, friction, expansion, cost]

## UX Review
[Top issues and fixes, or "skipped: no UI"]

## Consolidated Recommendations
### P0 (Before launch)
- [ ] …
### P1 (Launch week)
- [ ] …
### V2 (Post-launch)
- [ ] …
### Cut
- [ ] …
```

Remove duplicate findings across phases, so each issue appears once under its highest priority.

<!-- provenance: ported from DuoAI command review-feature.md, scrubbed 2026-11-29 -->
