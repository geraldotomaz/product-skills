# Tokens and theming

## Naming convention

Pattern: `category.concept.property.variant.state` — use only the parts you need.

| Category | Examples |
|---|---|
| color | `color.bg.default`, `color.bg.subtle`, `color.fg.muted`, `color.border.default`, `color.action.primary.bg.hover`, `color.feedback.danger.fg` |
| space | `space.1` … `space.24` (primitive), `space.inset.sm`, `space.stack.lg` (semantic) |
| size | `size.icon.sm`, `size.control.md` (height of inputs and buttons) |
| font | `font.family.body`, `font.size.300`, `font.weight.semibold`, `font.lineHeight.tight` |
| text (composite) | `text.body.md`, `text.title.lg` (family + size + weight + line height) |
| radius | `radius.sm`, `radius.md`, `radius.full` |
| shadow / elevation | `elevation.raised`, `elevation.overlay` |
| motion | `motion.duration.fast`, `motion.easing.enter` |
| z-index | `z.dropdown`, `z.modal`, `z.toast` |

Rules: lowercase, dot or dash separated consistently; no appearance words in semantic names (`blue`, `light`, `big`); numeric scales for primitives (`100–900`), t-shirt or role names for semantics.

## Tier example (Acme Learning)

```json
{
  "primitive": {
    "color": { "teal": { "400": "oklch(0.78 0.10 190)", "700": "oklch(0.50 0.09 190)" },
               "neutral": { "50": "oklch(0.98 0.003 190)", "900": "oklch(0.22 0.01 190)" } },
    "space": { "2": "8px", "4": "16px", "6": "24px" }
  },
  "semantic": {
    "light": { "color.action.primary.bg": "{color.teal.700}", "color.fg.default": "{color.neutral.900}" },
    "dark":  { "color.action.primary.bg": "{color.teal.400}", "color.fg.default": "{color.neutral.50}" }
  },
  "component": {
    "progressBar.fill": "{color.action.primary.bg}"
  }
}
```

## Theming

- **Light / dark:** same semantic names, different primitive mapping. Default to the OS preference; allow override; persist the choice; avoid a flash of the wrong theme on load (set the theme attribute before first paint).
- **High contrast:** a third mapping with stronger borders, no subtle backgrounds, thicker focus rings. Also honor `forced-colors` mode.
- **Multi-brand / white-label:** brand themes remap only a defined set of semantic tokens (primary, accent, font family, radius). Lock the rest so accessibility can't be broken by a brand config. Validate contrast automatically for each brand.
- **Density:** a compact mode remaps `size.control.*` and `space.inset.*`, not every component.

## Contrast verification

For every semantic foreground/background pair actually used together, in every theme, record the ratio:

| Pair | Light | Dark | Required |
|---|---|---|---|
| fg.default on bg.default | 15.1 | 14.2 | 4.5 |
| fg.muted on bg.default | 5.6 | 5.0 | 4.5 |
| action.primary.fg on action.primary.bg | 5.3 | 7.9 | 4.5 |
| border.default on bg.default (inputs) | 3.2 | 3.1 | 3.0 |
| focus.ring on bg.default | 4.8 | 6.0 | 3.0 |

(Values illustrative; compute real ones.) Automate this check in CI where possible.

## Multi-platform output

Keep one source (JSON in the W3C Design Tokens format or similar) and generate CSS variables, Tailwind theme, iOS and Android resources with a build tool (Style Dictionary or equivalent, pinned to an exact version). Generated files are not edited by hand.

## Migrating an existing codebase

1. **Inventory:** extract every color, spacing, font size and radius value in use, with counts.
2. **Cluster:** merge near-duplicates (`#0F766E`, `#0E7490`, `#0f766f` → one primary).
3. **Define tokens** for the clusters; map each old value to a token.
4. **Codemod** the replacements in batches by area; visual regression check each batch.
5. **Lint** to stop new raw values from appearing.
6. **Remove** dead tokens after usage reaches zero.

Track progress as "% of style values using semantic tokens" per app.
