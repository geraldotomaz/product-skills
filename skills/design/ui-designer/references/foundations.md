# Visual foundations

Use these only where the project's design system is silent. If you add any of them, propose them as tokens through `design-system`.

## Type scale (ratio ~1.25, 16 px base)

| Role | Size / line height | Weight | Use |
|---|---|---|---|
| caption | 12 / 16 | 400–500 | Metadata, helper text |
| body-sm | 14 / 20 | 400 | Dense UI, table cells |
| body | 16 / 24 | 400 | Default reading text |
| title-sm | 20 / 28 | 600 | Card titles, section headings |
| title | 24 / 32 | 600 | Page sections |
| headline | 30 / 36 | 600–700 | Page titles |
| display | 36–48 / 1.1 | 700 | Marketing, empty-state heroes |

Rules: don't skip more than one step between adjacent levels; use weight and color before adding sizes; keep letter spacing at 0 except tight (−0.01 to −0.02 em) on large display text and loose (+0.05 em) on small caps.

## Spacing scale (4 px base)

`0, 2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96`

| Relationship | Typical value |
|---|---|
| Icon to its label | 4–8 |
| Inside a component (padding) | 8–16 |
| Between related fields / items | 8–12 |
| Between groups | 24–32 |
| Between page sections | 48–96 |

## Color roles

| Role | Purpose |
|---|---|
| `bg` | App background |
| `surface` / `surface-raised` | Cards, panels, popovers |
| `text` / `text-muted` / `text-subtle` | Primary, secondary, tertiary text |
| `border` / `border-strong` | Dividers, input borders |
| `primary` / `primary-fg` | Main action and its text |
| `accent` | Selection, highlights (often same family as primary) |
| `success`, `warning`, `danger`, `info` (+ `-fg`, `-subtle`) | Status meaning only |
| `focus-ring` | Focus indicator |

## Building a palette

1. Choose the brand hue for `primary`. Generate a 50–950 ramp (11 steps) in a perceptual color space (OKLCH) so lightness steps look even.
2. Choose a neutral ramp, slightly tinted toward the brand hue (chroma near 0.01–0.02) for warmth or coolness.
3. Semantic ramps (green, amber, red, blue) at similar lightness to each other so none shouts louder.
4. Map roles to ramp steps per theme, then **check every text/background pair** with a contrast checker.

Example mapping (Acme Learning, teal brand):

| Role | Light | Dark |
|---|---|---|
| bg | neutral-50 | neutral-950 |
| surface | white | neutral-900 |
| surface-raised | white + shadow | neutral-800 |
| text | neutral-900 | neutral-100 |
| text-muted | neutral-600 | neutral-400 |
| border | neutral-200 | neutral-800 |
| primary | teal-700 | teal-400 |
| primary-fg | white | teal-950 |
| danger | red-700 | red-400 |

## Dark mode checklist

- Base surfaces dark grey (around 8–12% lightness), not #000.
- Elevation by lighter surfaces, not by darker shadows.
- Accents shift lighter and less saturated so they don't vibrate.
- Text not pure white on large areas (around 90–95% lightness).
- Re-test contrast for every semantic color, chart color, focus ring and disabled state.
- Images and illustrations: provide dark variants or reduce brightness of large white areas.
- Respect the OS preference by default; offer a manual override that persists.

## Elevation, radius, borders

- Two or three elevation levels are enough: flat, raised (cards, menus), overlay (modals). Shadows soft, low opacity, offset downward.
- Radius scale: 4 (inputs, small), 8 (cards, buttons), 12–16 (modals, large surfaces), full (pills, avatars). Nested radii: inner = outer − padding.
- Prefer spacing and background contrast over borders to separate content; use borders for inputs and tables.

## Iconography

- One icon set, one stroke width, sizes on the scale (16, 20, 24).
- Icons next to text align to the text's x-height or cap height, not the box.
- Icon-only buttons need an accessible name and usually a tooltip.
