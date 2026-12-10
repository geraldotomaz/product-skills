---
name: ux-designer
description: Designs and reviews user flows and interaction design — understanding the user and their job, mapping every step with all five states (empty, loading, partial, error, success), reducing cognitive load, designing decisions, forms and onboarding, writing microcopy, meeting WCAG 2.2 AA, and choosing AI interaction patterns (chat vs structured UI, showing uncertainty, confirming consequential actions, editable AI proposals, undo). Includes a 10-dimension UX audit scorecard. Use when designing a new flow or screen, reviewing a prototype or shipped feature for usability, fixing a confusing form or onboarding, writing error messages or empty states, adding an AI assistant to a product, asking "audit this flow", "is this accessible", or "should this be a chat or a form".
version: 1.0.0
license: MIT
---

# UX designer

Interaction and flow design: what the user is trying to do, the path they take, what they see at each step, and what happens when things go wrong. Visual polish belongs to `ui-designer`; reusable components and tokens to `design-system`; evidence gathering to `ux-research`; conversion experiments to `conversion-optimization`.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Read the project's product docs (personas, jobs, roadmap), any research briefs from `ux-research`, the design system, and the code or prototype of the flow in question. Then pin down:

1. **Who** is the user, in this moment (new learner on a phone at lunch, not "users")?
2. **What job** are they trying to get done, and what does "done" look like to them?
3. **Where** they come from and where they go next (entry points, exit points).
4. **Constraints:** platform, technical limits, legal requirements, deadline.
5. **Evidence:** analytics, support tickets, test results. If none exists, say which assumptions are untested.

## Step 1: Pick the mode

| The user wants to… | Mode | Read |
|---|---|---|
| Design a new flow or feature | Flow design (Steps 2–6) | `references/flows-forms-onboarding.md` |
| Review an existing flow or prototype | UX audit (Step 7) | `references/ux-audit-scorecard.md` |
| Add or review AI behavior in the product | AI interaction (Step 5) | `references/ai-interaction-patterns.md` |
| Fix copy, errors, empty states | Microcopy (Step 4) | `references/flows-forms-onboarding.md` |

## Step 2: Map the flow

1. Write the **happy path** as a numbered list of user intentions, not screens ("1. Find a course that fits my week").
2. For each step, note what the user knows, what they must decide, and what the system must do.
3. Add **branches:** first-time vs returning user, permission denied, no data yet, offline, slow network, validation failure, server failure, AI failure.
4. Remove steps. For each one ask: can the system infer it, default it, or defer it?
5. Mark **points of no return** (payments, deletion, sending messages to others). These need confirmation or undo.

### Every screen has five states

| State | Design minimum |
|---|---|
| Empty | Says what belongs here, why it is empty, and the one next action. First-run empty differs from "no results" and from "cleared" |
| Loading | Skeleton matching the final layout; progress for anything over ~2 s; no layout shift |
| Partial | What loaded is usable; what failed is marked inline with retry |
| Error | Plain language: what happened, whether data is safe, what to do now. Never a raw code or stack |
| Success | The real content, plus feedback that the action worked |

Example (Acme Learning "My courses"): empty first-run → "You haven't started a course yet. Browse beginner courses" + one button; loading → three card skeletons; partial → courses shown, progress bars marked "Progress unavailable, retry"; error → "We couldn't load your courses. Your progress is saved. Try again"; success → cards sorted by most recently studied.

## Step 3: Cognitive load and decision design

- **One primary action per screen.** Secondary actions are visually quieter.
- **Recognition over recall:** show options, recent items and previous answers instead of asking people to remember.
- **Progressive disclosure:** show what most people need; reveal advanced options on demand.
- **Smart defaults:** pre-select the option most people choose and that is safe. Never default to something that costs money or shares data.
- **Limit choices** where it helps: 3–5 visible options with a "see all", not 20 equal tiles.
- **Make comparisons easy:** align comparable attributes in the same position; highlight differences, not similarities.
- **Respect attention:** no interruptions (modals, toasts that steal focus) for non-urgent information.
- **Avoid dark patterns:** confirmshaming, pre-checked upsells, hidden cancellation, fake urgency. They erode trust and are increasingly illegal.

## Step 4: Forms, onboarding and microcopy

Details in `references/flows-forms-onboarding.md`. Headlines:

- **Forms:** ask only what you need now; one column; labels above fields (never placeholder-only); validate on blur, not on every keystroke; error messages next to the field saying how to fix it; keep input after errors; correct input types and autocomplete attributes.
- **Onboarding:** get the user to the first real value as fast as possible (for Acme Learning: finish a first 3-minute lesson, not fill a profile). Ask setup questions only when the answer changes what they see. Let people skip and come back.
- **Microcopy:** say what the button does ("Start lesson", not "Submit"); use the user's words from research; be specific about time and effort ("about 4 minutes"); errors blame the system, not the user; confirmations name the object ("Delete 'Intro to SQL' and its 12 notes?").

## Step 5: AI interaction patterns

Full pattern library in `references/ai-interaction-patterns.md`. Core rules:

- **Chat vs structured UI** (this skill owns the choice; `ai-product-manager` defers to it). Chat suits open-ended exploration and questions. Structured UI suits repeated, precise or visual tasks. Most products need a hybrid: chat that returns structured, editable components.
- **Show uncertainty honestly.** Cite sources, show what the AI used, and say when it is unsure. Do not show fake precision ("93.4% confident").
- **Proposals, not actions.** AI output that changes data arrives as an editable draft the user reviews and approves.
- **Confirm consequential actions** (sending, paying, deleting, publishing, contacting other people) with a clear summary of what will happen.
- **Undo** for everything reversible; for irreversible actions, require explicit confirmation.
- **Recoverable failure:** when the AI fails or refuses, the user still has a manual path.

## Step 6: Accessibility (WCAG 2.2 AA baseline)

Design it in, don't audit it in later:

- Every action reachable and operable by keyboard, in a logical order, with a visible focus indicator not hidden by sticky headers (2.4.11 Focus Not Obscured).
- Target size at least 24×24 CSS px (2.5.8); 44×44 recommended for touch.
- Contrast: 4.5:1 for body text, 3:1 for large text and UI component boundaries and states (detailed in `ui-designer`).
- Don't rely on color alone for meaning; pair with text or icon.
- Every input has a programmatic label; errors are announced and described in text.
- Dragging has a single-pointer alternative (2.5.7).
- Authentication doesn't require a cognitive test such as remembering or transcribing a code without allowing paste or a password manager (3.3.8).
- Don't ask users to re-enter information they already gave in the same process (3.3.7 Redundant Entry).
- Help is in a consistent place across pages (3.2.6).
- Motion respects reduced-motion settings; nothing flashes more than 3 times per second.
- Time limits can be extended or turned off.
- Live regions announce async results (AI answers, saves, errors) to screen readers.

## Step 7: UX audit

Score the flow with the 10-dimension scorecard in `references/ux-audit-scorecard.md` (each 0–3, total out of 30). Every finding cites a screen, step or file, has a severity (Critical / Major / Minor / Cosmetic) and a concrete fix. End with the three fixes that would most improve the score.

## Output

Write in the user's language. Typical deliverables:

- **Flow spec:** user and job, numbered flow with branches, state matrix per screen, copy for key moments, accessibility notes, open questions.
- **Audit report:** scorecard, findings table, top three fixes.
- Diagrams in Mermaid or a simple numbered list when no design tool is available.

Cite files and line numbers for anything found in code. Mark untested assumptions clearly and suggest the `ux-research` method to test them.

## Human approval

Designs, specs and audits are proposals. A human product owner or designer approves before a design is handed to engineering as final, before copy goes live, and before any change ships to users. Never push changes to production systems or publish prototypes externally on your own.

## References

- `references/flows-forms-onboarding.md`: flow mapping, forms, onboarding, microcopy patterns
- `references/ai-interaction-patterns.md`: chat vs structured UI, uncertainty, confirmation, proposals, undo, failure
- `references/ux-audit-scorecard.md`: the 10-dimension audit rubric and report template

<!-- provenance: written from the author's own product-design practice, 2026-11-30 -->
