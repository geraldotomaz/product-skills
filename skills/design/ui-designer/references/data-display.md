# Data display

For deep chart work (palettes, chart specs), use a dedicated data-visualization skill if the project has one. This file covers the interface around data.

## Pick the container

| Content | Use | Why |
|---|---|---|
| Many records with the same attributes, to compare or sort | Table | Columns make comparison fast |
| Items browsed by look or with varied content | Cards / grid | Visual scanning |
| One main attribute per item, quick scanning | List | Minimal noise |
| A single key number with context | Stat tile | Glanceable |
| Change over time, distribution, relationships | Chart | Shape matters more than exact values |

## Tables

- Left-align text, right-align numbers, center only short status icons.
- Tabular numerals; consistent decimals; units in the header ("Time (min)"), not every cell.
- Row height 40–48 px default, 32–36 px dense mode for expert users.
- Subtle zebra stripes or row dividers, not both. Hover highlight for clickable rows.
- Sticky header for long tables; sticky first column when scrolling horizontally.
- Sorting indicated in the header; filtering visible above the table with active filters shown as removable chips.
- Truncate long text with an ellipsis and full text on hover or in the detail view; never truncate numbers.
- On mobile, turn rows into stacked cards with the 2–3 most important fields, or allow horizontal scroll with a sticky first column.
- States: empty ("No learners enrolled yet. Share the course link."), no results after filtering (with "Clear filters"), loading skeleton rows, error with retry.

## Stat tiles

```
Weekly active learners
1,284            ▲ 8% vs last week
Goal: 1,500
```
- Label first, in plain words.
- The number large; the comparison small but present; the direction colored *and* marked with an arrow or sign.
- Specify the period. Avoid more than 4–6 tiles in a row.

## Charts

- Choose by the question: trend → line; compare categories → horizontal bar (sorted); part of a whole with ≤ 5 parts → stacked bar or a single 100% bar; distribution → histogram.
- Avoid pie charts with many slices, 3D effects, dual y-axes and decorative gradients.
- Start bar chart axes at zero. Line charts may zoom, but say so.
- Label series directly at the line end instead of a separate legend when possible.
- Gridlines light and few; remove chart borders.
- Use ≤ 6 categorical colors; highlight the one series that matters and grey the rest.
- Colors must be distinguishable in both themes and for color-blind users; don't rely on red/green alone.
- Provide a text summary or data table alternative for screen reader users.

## Dashboards

- Start from the decisions the viewer makes, not from available data. Each tile answers a question.
- Top-left: the most important number. Then trends. Then detail tables.
- Consistent time range control for the whole page; show the last updated time.
- Fewer tiles beat more. If nobody would act on a number, remove it.

## Numbers and formatting

- Locale-aware formatting (1,284 vs 1.284); abbreviate large values (12.4k) only where exact values aren't needed, with the exact value on hover.
- Percentages: 0 decimals unless differences are small; always show the base when it's small ("3 of 4 learners", not "75%").
- Dates: relative for recent ("2 h ago"), absolute for older ones, with the full timestamp on hover.
- Stress test with 0, 1, very large values, negative values, missing values and long labels.
