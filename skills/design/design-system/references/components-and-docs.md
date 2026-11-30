# Components and documentation

## Component API checklist

- [ ] Name says what it is, from the user's point of view (`Tabs`, not `SegmentSwitcher2`)
- [ ] Props: `variant` for intent, `size` for scale, explicit state props; no conflicting booleans
- [ ] Sensible defaults: the most common, safest use needs no props
- [ ] Composition via subcomponents or slots for complex structures
- [ ] Controlled and uncontrolled modes where state is involved (`value` + `onValueChange`, `defaultValue`)
- [ ] Forwards refs and native attributes to the underlying element
- [ ] `className` / `asChild` for layout only; documented as such
- [ ] All states: hover, focus-visible, active, disabled, loading, invalid, selected, read-only
- [ ] Uses semantic or component tokens only
- [ ] Works in light, dark and high-contrast themes; respects reduced motion
- [ ] Handles long content, translations and RTL
- [ ] Typed props with descriptions (shown in docs automatically)
- [ ] Tests: behavior (keyboard, interactions), accessibility (axe), visual regression per state

## Accessibility built in, by component type

| Component | Must handle |
|---|---|
| Button | Native `<button>`; accessible name required for icon-only; `aria-busy` / disabled handling while loading; no `div` buttons |
| Link | Native `<a href>`; distinguishable from text not by color alone |
| Text input | Visible label tied to input; description and error via `aria-describedby`; `aria-invalid`; `autocomplete` passthrough |
| Checkbox / radio / switch | Native or correct roles; label clickable; group label (`fieldset`/`legend` or `role="group"` + label) |
| Select / combobox | Full keyboard (arrows, type-ahead, Esc, Enter); announces options and selection |
| Dialog | Focus moves in on open and returns on close; focus trapped; Esc closes; `aria-labelledby` title; background inert |
| Menu / dropdown | Arrow-key navigation, Esc to close, focus return, correct menu roles |
| Tabs | Arrow keys between tabs, Tab into panel, `aria-selected`, panels labelled |
| Toast | Announced via live region; doesn't steal focus; long enough to read or persistent for errors; pause on hover/focus |
| Tooltip | Opens on hover **and** focus; dismissible with Esc; never the only place for essential info |
| Progress | `role="progressbar"` with value, min, max and a label |
| Slider | Keyboard operable; also offer a text input when precision matters (single-pointer alternative to dragging) |

All: target size ≥ 24×24 px, focus ring ≥ 3:1 contrast, no color-only meaning.

## Documentation page template

```
# ProgressBar                                  Status: stable · Since 2.3.0

Shows how much of a known, finite task is complete.
Use for: lesson and course progress, uploads with known size.
Don't use for: unknown durations (use Spinner), scores or ratings (use Meter).

## Examples
Default · Sizes (sm, md) · Tone success · With visible label · In a card

## Props
| Prop | Type | Default | Description |
| value | number | — | Current value (required) |
| max | number | 100 | Maximum value |
| label | string | — | Accessible label (required) |
| size | "sm" \| "md" | "md" | Height |
| tone | "default" \| "success" | "default" | Use success only at 100% |

## Accessibility
role="progressbar" with aria-valuenow/min/max; label announced; color is not the only cue (percentage text available).

## Content
Label says what is progressing: "Course progress", not "Progress".

## Do / Don't
Do show the percentage next to the bar when space allows. Don't animate on every render.

## Related
Spinner · Meter · Stepper

## Changelog
2.3.0 added tone · 2.1.0 initial release
```

## Contribution flow

1. **Propose:** issue with the use case, screenshots of where it's needed (≥ 2 places or a clear upcoming need), and whether an existing component could be extended.
2. **Triage (owners, within an agreed time):** accept as new component / accept as variant of existing / reject with reason / keep local for now.
3. **Design:** API and states agreed with owners; accessibility plan written.
4. **Build:** code, stories for every state, tests, docs page, changelog entry.
5. **Review:** owners + accessibility check + visual regression approval.
6. **Release:** versioned; announced to consumers with migration notes if relevant.

## Status lifecycle

`experimental` (API may change, use with caution) → `stable` (semver guarantees) → `deprecated` (replacement named, removal date) → removed (major version).

## Measuring adoption

- Share of UI built from system components (by import count or screen audit)
- Count of raw values / detached styles in product code over time
- Number of local duplicates of system components
- Time for a team to build a standard screen
- Consumer satisfaction survey each quarter
