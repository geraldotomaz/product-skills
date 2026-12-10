---
name: design-system
description: Builds, documents, governs and enforces a product design system — design tokens in three tiers (primitive, semantic, component), light/dark and brand theming, component API design, accessibility built into components, documentation, contribution and governance, semantic versioning and deprecation, plus a gate mode that reviews a UI change against the system and separates hard violations (block) from soft ones (warn). Tool-agnostic, with Tailwind + shadcn/ui + Radix as one worked example and versions always pinned. Use when starting or auditing a design system, adding or renaming tokens, adding dark mode or a second brand, designing a new shared component or variant, writing component docs, deciding whether something belongs in the system, releasing a breaking change, or asking "does this PR follow the design system" or "review this UI against our tokens".
version: 1.0.0
license: MIT
---

# Design system

A design system is the product's shared visual and interaction language, shipped as **tokens + components + documentation + a process**. Its job is to make the right thing the easy thing. Visual decisions for a single screen belong to `ui-designer`; flows to `ux-designer`; implementation details to `frontend-engineer`.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Find what already exists before proposing anything:

1. **Tokens:** CSS variables, `tailwind.config.*` or `@theme` blocks, `tokens.json`, theme files, Figma variables.
2. **Components:** `components/ui/` or a package, Storybook, usage counts across the codebase.
3. **Docs and process:** README, contribution guide, changelog, owners (CODEOWNERS), release process.
4. **Consumers:** which apps and teams use it, on which platforms (web, iOS, Android, email).
5. **Pain:** where do teams diverge? Search for hard-coded hex values, arbitrary pixel values, and duplicate components (three different modals).

Never rewrite a working system from scratch. Evolve it with migrations.

## Step 1: Pick the mode

| The user wants to… | Mode | Read |
|---|---|---|
| Create or restructure tokens, theming | Tokens (Step 2) | `references/tokens-and-theming.md` |
| Design or review a shared component | Components (Step 3) | `references/components-and-docs.md` |
| Set up docs, contribution, versioning | Governance (Steps 4–5) | `references/components-and-docs.md` |
| Check a UI change against the system | Gate (Step 6) | `references/gate-review.md` |

## Step 2: Tokens in three tiers

| Tier | Purpose | Example | Who uses it |
|---|---|---|---|
| **Primitive** | Raw values, the full palette and scales | `color.teal.700`, `space.4`, `font.size.16` | Only semantic tokens |
| **Semantic** | Meaning and role; switch per theme | `color.text.default`, `color.action.primary.bg`, `space.inset.md` | Components and product code |
| **Component** | Overrides for one component, only when needed | `button.primary.bg`, `input.border.focus` | That component |

Rules:
- Product code uses **semantic** tokens, never primitives and never raw values.
- Names describe **role**, not appearance: `color.feedback.danger.fg`, not `color.red-text`.
- Themes (light, dark, high contrast, a second brand) remap semantic → primitive. Components don't change.
- Keep tokens in one source of truth (a JSON or the CSS layer) and generate platform outputs from it if you ship to several platforms.
- Every token has a description and, for color pairs, a verified contrast ratio in every theme.
- Add a token only when a value is reused with the same meaning at least twice, or has a clear role.

## Step 3: Components

Component API principles (details in `references/components-and-docs.md`):

- **Built on accessible primitives.** Keyboard support, focus management, ARIA roles and labels are part of the component, so product teams can't forget them. Headless libraries (Radix, React Aria, Headless UI, Ark) are good foundations.
- **Small, predictable props.** `variant` (intent: primary, secondary, ghost, danger), `size` (sm, md, lg), state props (`disabled`, `loading`, `invalid`). Avoid boolean explosions (`isPrimary`, `isLarge`, `isRed`).
- **Composition over configuration.** `<Dialog><DialogTitle/><DialogContent/></Dialog>` beats a dialog with 25 props.
- **Escape hatches, controlled.** Allow `className` / `asChild` for layout, not for overriding colors or spacing outside tokens.
- **All states built in:** hover, focus-visible, active, disabled, loading, invalid, selected, read-only.
- **Respects themes and motion settings** automatically.
- **Content-proof:** long text, translations, RTL, missing data.

Acme Learning example: one `ProgressBar` with `value`, `max`, `label` (required for accessibility), `size`, and `tone` (`default | success`) replaces four hand-made progress bars in course cards, lesson headers, dashboards and certificates.

## Step 4: Documentation

Each component page has: purpose and when **not** to use it, live examples of every variant and state, props table, accessibility notes (keyboard map, screen reader behavior), content guidelines, do/don't examples, related components, and status (`experimental`, `stable`, `deprecated`). Tokens have a searchable reference showing value per theme. Template in `references/components-and-docs.md`.

## Step 5: Governance, contribution and versioning

- **Ownership:** a named owner or small core team; CODEOWNERS on the system's directories.
- **Contribution path:** propose (issue with use case and evidence it's reused) → review by owners (fits principles? duplicates something?) → build with docs, tests and accessibility checks → release.
- **What belongs in the system:** a pattern used, or clearly needed, in at least two places, with stable behavior. One-offs stay in product code until they repeat.
- **Semantic versioning:** patch = fixes with no API change; minor = new components, variants or tokens; major = removed or renamed tokens or props, changed defaults, visual changes that break layouts.
- **Deprecation:** mark deprecated with a console warning and docs note, give a replacement and a codemod or migration guide, keep it for at least one minor cycle (or an agreed period) before removal.
- **Changelog** for every release, written for consumers ("`Button` `variant="link"` added"), plus visual regression screenshots for changed components.
- **Pin dependency versions** in examples and installs (exact versions, lockfile committed). Never instruct `@latest`; upgrades are deliberate and tested.

## Step 6: Gate mode

Review a UI change (PR, branch, screenshot or design file) against the system. Full checklist in `references/gate-review.md`.

- **Hard violations (block):** raw color/spacing/type values where a token exists; primitive tokens used in product code; a new component duplicating an existing one; removed focus styles; missing accessible name or keyboard support; contrast below AA in any theme; breaking a component's documented API; dependency added at an unpinned version.
- **Soft violations (warn):** a near-miss value that probably should be a token; a one-off variant that may belong in the system; inconsistent but valid spacing choices; missing docs for a new pattern; layout escape hatches used heavily.

Output a verdict: **Pass**, **Pass with warnings**, or **Blocked**, with each finding as `file:line → rule → fix`. The gate advises; a human reviewer decides whether to merge.

## Worked example: Tailwind + shadcn/ui + Radix

One possible stack, not a requirement. Pin exact versions in `package.json` and commit the lockfile, for example `"tailwindcss": "4.1.11"` and `"@radix-ui/react-dialog": "1.1.14"` (check what your project already resolves; don't copy version numbers blindly), and run the shadcn CLI with a pinned version (`npx shadcn@<exact-version> add button`) rather than `@latest`.

- **Primitives and semantics as CSS variables**, themes by remapping in `.dark` / `[data-theme]`:
  ```css
  :root { --teal-700: oklch(0.5 0.09 190); --neutral-900: oklch(0.22 0.01 190);
          --color-primary: var(--teal-700); --color-fg: var(--neutral-900); }
  .dark  { --color-primary: oklch(0.78 0.1 190); --color-fg: oklch(0.94 0.005 190); }
  ```
- **Expose semantic tokens to Tailwind** (v4 `@theme inline { --color-primary: var(--color-primary); }` or the `theme.extend` config in v3) so classes read `bg-primary text-fg`, never `bg-[#0f766e]`.
- **shadcn/ui components are copied into your repo** (`components/ui/`), so you own them: they are your system's components, with Radix handling behavior and accessibility. Variants live in one place (for example with `cva`).
- **Lint the rules:** forbid arbitrary color values and primitive classes in product code (a custom ESLint rule or a grep in CI); visual regression tests in Storybook; accessibility checks (axe) on every component story.

Equivalent approaches: Style Dictionary + CSS Modules, vanilla-extract, Panda CSS, MUI theming, native platform tokens.

## Output

Write in the user's language. Deliverables by mode: token map (tier, name, value per theme, contrast), component spec (API, states, accessibility, docs), governance doc (owners, contribution flow, versioning, deprecation policy), or gate report (verdict + findings).

## Human approval

Changes to the system affect every product team. Get explicit approval from the system owner before adding, renaming or removing tokens or components, before publishing a release or package, and before merging a breaking change. Never publish packages or push releases yourself.

## References

- `references/tokens-and-theming.md`: naming, tiers, theming, multi-brand, contrast verification, migration
- `references/components-and-docs.md`: component API checklist, accessibility per component type, doc template, contribution flow
- `references/gate-review.md`: gate checklist, hard vs soft rules, report format

<!-- provenance: written from the author's own product-design practice, 2026-11-30 -->
