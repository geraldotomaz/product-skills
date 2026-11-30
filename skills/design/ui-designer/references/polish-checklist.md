# Polish checklist

Run before a design review, a PR merge or a release. Mark each item pass / fail / N/A and fix fails before asking for approval.

## System use
- [ ] Only existing tokens for color, spacing, type, radius and shadow (no stray hex values or arbitrary pixel sizes)
- [ ] Existing components used; no near-duplicates of a system component
- [ ] Any new token or variant is proposed to `design-system`, not hard-coded

## Hierarchy and layout
- [ ] One clear focal point and one primary action per view
- [ ] Squint test passes
- [ ] Every element aligns to the grid or to a neighbor's edge
- [ ] Spacing within groups is smaller than between groups, consistently
- [ ] No orphaned single words in headings at common widths (use balanced text wrapping where available)

## Typography
- [ ] Only sizes from the type scale; ≤ 3 weights
- [ ] Body text ≥ 16 px for reading, line length 45–75 characters
- [ ] Tabular numerals in tables and counters
- [ ] Consistent capitalization (sentence case)

## Color and contrast
- [ ] Text 4.5:1, large text 3:1, UI boundaries and icons 3:1, in **both** light and dark themes
- [ ] Focus ring visible on every interactive element in both themes
- [ ] No meaning carried by color alone
- [ ] Accent color used sparingly

## States
- [ ] Hover, focus-visible, active, disabled, loading, selected and error designed for each interactive component
- [ ] Empty, loading, partial, error and success designed for each screen (see `ux-designer`)
- [ ] No layout shift when loading completes or errors appear

## Content stress test
- [ ] Long names, long translations (+40%), and right-to-left text if supported
- [ ] Zero items, one item, thousands of items
- [ ] Missing images and avatars have fallbacks
- [ ] Real copy, no lorem ipsum or "Unlock the power of…"

## Responsive
- [ ] Works at 320, 375, 768, 1024, 1440 px widths
- [ ] Works at 200% browser zoom and with larger OS text size
- [ ] Touch targets ≥ 24×24 px (44×44 recommended)
- [ ] No horizontal page scroll on mobile

## Motion
- [ ] Every animation has a purpose; durations within 100–400 ms
- [ ] `prefers-reduced-motion` respected
- [ ] Nothing flashes more than 3 times per second

## Distinctiveness
- [ ] Would someone recognize this as the product without the logo?
- [ ] No generic AI-app tells (gradient overload, sparkle icons everywhere, glass cards, emoji section icons)

## Final
- [ ] Screenshots of light and dark, mobile and desktop attached for review
- [ ] Human approval recorded before merge or release
