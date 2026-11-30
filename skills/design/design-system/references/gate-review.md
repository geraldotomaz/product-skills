# Gate review

Review a UI change against the design system and return a verdict. The gate is advisory: it never merges, blocks pipelines on its own authority, or edits the system. A human reviewer decides.

## Inputs

- The diff (files changed), or screenshots / design file for design-stage review
- The system's token source, component list and docs
- Project-specific rules (lint config, CONTRIBUTING, CLAUDE.md)

## Procedure

1. List changed UI files and new or modified components.
2. Search the diff for raw values: hex/rgb/hsl/oklch literals, arbitrary Tailwind values (`[#…]`, `[13px]`), inline styles, pixel values outside the spacing scale, font sizes outside the type scale.
3. Check imports: are system components used where they exist? Any new local component that duplicates one (same role, similar markup)?
4. Check tokens: semantic tokens in product code; primitives only inside the token layer.
5. Check accessibility on changed interactive elements: name, role, keyboard, focus visibility, contrast in all themes, target size.
6. Check themes: does it render correctly in light, dark and high contrast? Any hard-coded color that won't switch?
7. Check API use: documented props only; no overriding component internals via deep selectors or `!important`.
8. Check dependencies: any new UI dependency, and is it pinned to an exact version?
9. Classify each finding as hard or soft. Write the report.

## Hard violations (Blocked)

| ID | Rule |
|---|---|
| H1 | Raw color, spacing, type, radius or shadow value where a token exists |
| H2 | Primitive token used directly in product code |
| H3 | New component duplicates an existing system component |
| H4 | Focus indicator removed or invisible |
| H5 | Interactive element without accessible name, correct role or keyboard support |
| H6 | Text or UI contrast below WCAG 2.2 AA in any supported theme |
| H7 | Component internals overridden (deep selectors, `!important`, forked copy) breaking its documented API or states |
| H8 | Color hard-coded so theme switching breaks |
| H9 | New dependency or system package referenced at an unpinned or `@latest` version |
| H10 | Deprecated component or token used after its removal date |

## Soft violations (Pass with warnings)

| ID | Rule |
|---|---|
| S1 | Value close to a token (e.g. 15 px vs `space.4` = 16 px): probably should use the token |
| S2 | Local variant or pattern used in 2+ places: candidate for the system |
| S3 | Valid tokens but inconsistent with similar screens (different spacing between the same kind of groups) |
| S4 | Heavy use of layout escape hatches (`className` overrides) on one component |
| S5 | New pattern without documentation or story |
| S6 | Deprecated component still used (before removal date) |
| S7 | Missing designed state (empty, loading, error) on a new screen — flag to `ux-designer` |

## Verdict rules

- Any hard violation → **Blocked**
- No hard, one or more soft → **Pass with warnings**
- None → **Pass**

A reviewer may accept a hard violation as an explicit, documented exception (with an issue to fix it or to extend the system). Record the exception in the report.

## Report format

```
Design system gate: <PR / branch / screen>
Verdict: Blocked (2 hard, 3 soft)

Hard
- H1 app/courses/CourseCard.tsx:42 → `bg-[#0f766e]` → use `bg-primary`
- H5 app/courses/CourseCard.tsx:58 → icon-only bookmark button has no accessible name → add aria-label="Save course"

Soft
- S1 app/courses/CourseCard.tsx:31 → `p-[15px]` → use `p-4` (16 px)
- S2 app/courses/LevelBadge.tsx → same pill as app/lessons/TagPill.tsx → propose `Badge` variant to the system
- S5 LevelBadge has no story

System gaps found (propose to owners): Badge needs a "level" variant
Exceptions accepted: none
```

## Automating parts of the gate

- Lint rules for arbitrary values and primitive class names
- Stylelint for raw colors in CSS
- axe checks in component stories and end-to-end tests
- Visual regression on changed components in both themes
- Dependency check that rejects unpinned ranges for UI packages

Automation catches H1, H2, H8, H9 well; H3, H7 and the soft rules need human or model judgment.
