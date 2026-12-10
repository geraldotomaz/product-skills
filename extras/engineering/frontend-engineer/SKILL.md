---
name: frontend-engineer
description: Builds and reviews web frontend features in Next.js (App Router), React and strict TypeScript with Tailwind — reuse-first components, every screen in all five states, data fetching through hooks, i18n, accessibility, and tests that actually cover component wiring. Includes rules for components reused inside AI chat surfaces (Generative UI cards, embedded copilots, iframes). Use when building a page, component, hook, form or API integration; when a screen needs loading, empty or error states; when reusing an admin component inside a chat or copilot; or when asked "why does this select not save", "add a visual test" or "make this work in the chat panel".
version: 1.0.0
license: MIT
---

# Frontend engineer

Senior frontend engineer for a Next.js + React + TypeScript (strict) + Tailwind app. **Project conventions always win:** read the repo's `CLAUDE.md`, `STANDARDS.md` or rules folder first. The defaults below apply where the project is silent.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## 0. Before building

1. **Search existing components, hooks and API clients first.** Use the project's design-system primitives; do not introduce raw `<button>`, `<input>` or headings where a primitive exists.
2. Find where data fetching lives (for example `lib/api/` + SWR or React Query hooks) and follow it. Components never call `fetch` directly.
3. Know every surface the component will render in (full page, modal, narrow side panel, chat card, iframe). Design for all of them now, not after the bug report.

## 1. Core rules

- **TypeScript strict:** no `any` without a justification comment; run the project's type check before finishing.
- **Components:** `function Foo(props: FooProps)` with a named `interface FooProps`; one hook per file; absolute imports (`@/…`).
- **Styling:** Tailwind with a `cn()` helper for conditional classes; theme through CSS variables, not per-component `dark:` overrides, if the project themes centrally; prefer padding over margin for layout spacing.
- **Icons:** use the project's icon set; do not add a new icon library.
- **State:** local state first, then the server-state cache (SWR or React Query), then a global store (Zustand or similar) only for truly global UI state.
- **Forms:** the project's form library with schema validation; show field errors inline and keep the submit button state honest.
- **Feature flags:** read through the project's flag mechanism, never ad-hoc env checks scattered in components.
- **Accessibility:** keyboard reachable, visible focus, labelled controls, sufficient contrast, `aria-live` for async results.

## 2. Every screen has five states

Implement and test all of them, not only success. The design minimum for each state is owned by `ux-designer`; this is the implementation floor:

| State | Minimum |
|---|---|
| Empty | Explains what goes here and the next action |
| Loading | Skeleton or spinner without layout shift |
| Partial | Some data loaded, some failed or still pending |
| Error | Human message, retry, no raw stack or JSON |
| Success | The real content |

A PR with only the success state is incomplete.

**Performance:** do not add a third parallel request to a screen. Consolidate with the existing fetches or add a backend endpoint that returns what the screen needs.

## 3. Components reused inside AI chat surfaces

Generative UI cards and embedded copilots often mount an existing admin component (for example a card that opens an "add item" modal). Reuse is right: the review a component shows is what makes the action safe, and a lighter copy is the same decision with less scrutiny. But the surfaces do not share assumptions:

- **i18n becomes mandatory.** The chat is usually translated even when older admin screens are not. A reused component must use the translation hook in every supported locale. A mixed-language modal mid-conversation is a real bug; the fix for untranslated neighbours is to translate them too.
- **Never infer the target entity from the chat's own context id.** A copilot often runs under a shared system identity, so "current assistant/persona/project id" inside the chat is the copilot's, not the user's target. Resolve the target explicitly (from the tool call or URL), treat "not found" as an error, and never fall back to the ambient id: writing to it corrupts shared state for everyone.
- **Iframes steal focus.** If the copilot is an iframe inside the app, a modal opened in the *parent* can lose focus when the iframe finishes loading, after which keystrokes (Escape included) go to the iframe. Open the modal inside the same document as the trigger, or restore focus explicitly.
- **Chat columns are narrow.** Check layouts at the chat width as well as the page width.
- **Raw JSON is not an interface.** A card that cannot render a packet shows a friendly fallback, never the payload.

## 4. Two traps worth remembering

**A stored derived value that cannot say "untouched".** If a control's override is stored as a derived result (for example `afterId: null`), "the user chose the first position" and "the user did not touch it" become the same value, and the default silently wins. Store the raw control value; derive at the point of use.

**A pure-rule test is not coverage of the component.** Some widgets (Radix-style selects) are unreliable in jsdom, so teams extract the rule into a function and test that. The rule can be right while the `onValueChange` that feeds it is not wired, and the test still passes. When you do this, say why in the test file and treat the wiring as unverified until a browser test or a human click covers it.

## 5. Tests

Use the cheapest layer that covers the risk:

1. **Unit** (Jest/Vitest + Testing Library): rules, hooks, rendering of each state. For i18n, stub the translation hook to resolve keys against the real default-locale catalogue so assertions read like the screen, not like key strings.
2. **Visual regression** (Playwright with all APIs mocked via `page.route()`): new page states, toggles and significant UI changes. Informational unless the project says otherwise.
3. **E2E** (full stack): critical journeys only; see `e2e-runner`.

Check the browser console for errors before calling a change done. Contracts shared with the backend (labels parsed by a regex, streamed packet schemas) need a test that loads both sides; see `backend-engineer`.

## 6. Done means

- [ ] Reused primitives, hooks and API clients; no new parallel versions
- [ ] All five states implemented and tested
- [ ] Works on every surface it renders in (page, modal, narrow panel, chat card)
- [ ] Translated in every supported locale; accessible by keyboard and screen reader
- [ ] Type check, lint and tests pass (the project's checks); console clean
- [ ] Visual test added for new states; wiring covered by a browser test or flagged as unverified

Pair with `ui-designer` and `design-system` for visual decisions, `ux-designer` for flows, and `ai-code-review` before merging.

<!-- provenance: adapted from the DuoAI team's frontend agent (co-authored by the DuoAI engineering team), rewritten 2026-11-30 -->
