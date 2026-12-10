---
name: ui-designer
description: Visual interface design and review — hierarchy, type scale, spacing system, color and contrast in light and dark themes, layout and responsive grids, component states, motion that respects reduced-motion, data display, and a final polish checklist. Honors the project's existing design system before inventing anything, and steers away from generic "AI-looking" UI. Use when designing or restyling a screen, page or component; when a UI "looks off", "feels cluttered", "looks like every other AI app" or "needs polish"; when choosing fonts, colors or spacing; when building dark mode; when laying out a dashboard, table or chart; or when reviewing a screenshot or PR for visual quality before release.
version: 1.0.0
license: MIT
---

# UI designer

Visual design: making an interface clear, calm and recognizably the product's own. Flows and states belong to `ux-designer`; tokens, component APIs and governance to `design-system`; implementation to `frontend-engineer`.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Honor the existing system first

Before proposing anything visual:

1. **Find the design system.** Look for tokens (CSS variables, `tailwind.config.*`, `tokens.json`, theme files), a component library (`components/ui/`), brand guidelines and Storybook or Figma links.
2. **Use what exists.** Existing tokens, components and patterns win over your taste. A new color, font size or spacing value needs a reason the system can't cover; if so, propose it as a system change via `design-system`, not a one-off.
3. **Collect references:** screenshots of the current product, brand assets, and two or three products the team admires and why.
4. **Clarify the brief:** who uses this, on which devices, in what context (quick glance on a phone vs hours at a desk), and the one thing the screen must communicate.

If there is no system, set a minimal one (type scale, spacing scale, color roles, radius, shadow) before designing screens. See `references/foundations.md`.

## Step 1: Hierarchy

Every screen answers three questions in order: **Where am I? What matters most here? What do I do next?**

- One focal point per view. If everything is bold, nothing is.
- Build hierarchy with, in order of subtlety: **position → size → weight → color → contrast → decoration**. Reach for the subtlest tool that works.
- De-emphasize secondary content (lighter color, smaller size) instead of emphasizing the primary even more.
- Group by proximity: related items closer together than unrelated ones. Spacing does the work borders usually do badly.
- Squint test: blur the screenshot. The primary action and main content should still stand out.

## Step 2: Typography

- One typeface family is usually enough; two at most (e.g. a display face for headings + a text face). Prefer a high-quality variable font with good numerals.
- Use a **modular type scale** (ratio 1.2–1.25 for dense apps, 1.25–1.333 for marketing). Example: 12 / 14 / 16 / 20 / 24 / 30 / 36 / 48.
- Body text 16 px on web (never below 14 px for reading text), line height 1.4–1.6 for body, 1.1–1.25 for large headings.
- Line length 45–75 characters for reading text.
- Limit weights to 2–3 (regular, medium, semibold/bold).
- Tabular numerals for numbers in tables and changing values.
- Sentence case for UI labels and headings; reserve all-caps for tiny overlines with added letter spacing.

## Step 3: Spacing and layout

- **Spacing scale on a 4 px base:** 4, 8, 12, 16, 24, 32, 48, 64, 96. No arbitrary values.
- More space between groups than within them (e.g. 8 inside a field group, 24 between groups, 48 between sections).
- **Grid:** 4 columns on mobile, 8 on tablet, 12 on desktop, with 16–24 px gutters; max content width around 1200–1280 px for apps, ~680 px for reading.
- **Responsive:** design mobile and desktop together; define what reflows, what hides behind disclosure, and what changes from table to cards. Test at 320 px wide and at 200% zoom.
- Align everything to something. Ragged left edges are the most common sign of an unpolished UI.

## Step 4: Color and contrast

Details and palette method in `references/foundations.md`.

- Define colors by **role** (background, surface, text-primary, text-secondary, border, primary, success, warning, danger, info), never by hex in components.
- Mostly neutrals; one primary accent used sparingly for the main action and selected state; semantic colors only for meaning.
- **Contrast (WCAG 2.2 AA):** text 4.5:1, large text (≥ 24 px, or ≥ 18.66 px bold) 3:1, UI component boundaries, focus rings and meaningful icons 3:1 against adjacent colors.
- Never use color alone to convey meaning; add text, icon or pattern.
- **Dark mode is its own design, not an inversion:** dark grey surfaces (not pure black), lighter surfaces for elevation instead of shadows, desaturated accents, slightly reduced text contrast to avoid glare (still ≥ 4.5:1), and re-checked semantic colors. Test both themes for every screen.

## Step 5: Components and states

Every interactive component needs designed states: **default, hover, focus-visible, active/pressed, disabled, loading, selected, error**, and read-only where relevant.

- Focus-visible is a clear ring (≥ 2 px, 3:1 contrast), never removed.
- Disabled elements still readable; explain why something is disabled where possible.
- Loading states keep the component's size (no layout jumps).
- Touch targets ≥ 24×24 px minimum, 44×44 px recommended on touch devices.
- Use the system's components; if a variant is missing, propose it to `design-system`.

## Step 6: Motion

- Motion explains change (where something came from, where it went, what caused it). It is never decoration that delays the user.
- Durations: 100–200 ms for small UI feedback, 200–300 ms for panels and modals, rarely over 400 ms. Ease-out for entering, ease-in for leaving.
- Animate `transform` and `opacity`, not layout properties.
- **Respect `prefers-reduced-motion`:** replace movement with fades or instant changes; stop autoplaying and parallax effects.
- Nothing flashes more than three times per second.

## Step 7: Data display

Details in `references/data-display.md`.

- Tables for comparing records; cards for browsing heterogeneous items; lists for scanning one attribute.
- Right-align numbers, left-align text, use tabular numerals and consistent decimal places.
- Charts: choose by question (trend → line, comparison → bar, part-of-whole with few parts → stacked bar). Label directly instead of legends where possible; start bar axes at zero.
- Stat tiles show the number, the comparison (vs last period) and what "good" looks like.
- Design empty, loading and error states for every chart and table.

## Step 8: Avoid generic "AI-looking" UI

Signs a screen looks auto-generated and interchangeable: purple-to-blue gradients on everything, glassmorphism cards, sparkle icons on every AI feature, centered hero + three feature cards, emoji as section icons, oversized rounded corners on every element, uniform drop shadows, generic stock 3D illustrations, and lorem-style copy ("Unlock the power of…").

Instead:
- Derive the look from the product's brand and its users' world (Acme Learning: the calm, focused feel of a well-made notebook, not a neon dashboard).
- Use real content and real data in designs, never placeholder copy.
- Pick a few distinctive decisions (a typeface, an accent color, an illustration style, a layout rhythm) and apply them consistently.
- Mark AI features by what they do, not with sparkles.
- Restraint: fewer colors, fewer effects, more whitespace and better typography.

## Step 9: Polish

Run the checklist in `references/polish-checklist.md` before any review or release: alignment, spacing consistency, type scale use, contrast in both themes, all states, real content stress tests (long names, zero, 10,000, translations), responsive breakpoints and reduced motion.

## Output

Write in the user's language. Depending on the request:
- **Design proposal:** brief, references, layout description or code (using the project's tokens and components), states, light/dark notes, responsive behavior.
- **Visual review:** findings with screenshot region or file:line, the principle broken, severity (Critical / Major / Minor / Cosmetic) and a concrete fix using existing tokens.

## Human approval

Visual proposals are drafts. A designer or product owner approves before new tokens or brand-level changes are adopted, before a redesign is merged, and before anything ships to users. Do not publish design files, screenshots of unreleased features or brand assets externally without approval.

## References

- `references/foundations.md`: type scale, spacing, color roles, palette and dark mode method, elevation, radius
- `references/data-display.md`: tables, cards, charts, stat tiles, dashboards
- `references/polish-checklist.md`: pre-release visual checklist

<!-- provenance: written from the author's own product-design practice, 2026-11-30 -->
