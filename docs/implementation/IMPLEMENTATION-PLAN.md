# Implementation plan

Revision 2. Covers stage S0 in detail; later stages are planned only after the S0 gate (see `docs/strategy/PRODUCT-ROADMAP.md`).

## S0 work items (2 weeks, part-time)

| # | Task | Files | Done when | Owner action |
|---|---|---|---|---|
| 1 | Provenance decision for 3 DuoAI-adapted skills | `skills/engineering/*`, `CREDITS.md`, README, `docs/architecture/SECURITY.md` | **Done 2026-12-01:** permission granted by DuoAI's CEO; noted in `CREDITS.md` | — |
| 2 | Move engineering skills to `extras/` | `extras/engineering/*`, `map/build_map.py` (include extras with a flag), README | **Done**. Default install and plugin list contain product skills only; map still shows extras | — |
| 3 | Install docs for every surface | README | **Done** (marketplace install tested in an isolated config). Tested by hand: Claude Code (`/plugin`), `npx skills add` (Codex, Cursor), claude.ai/Desktop zip upload | — |
| 4 | Marketplace file | `.claude-plugin/marketplace.json` | **Done**. `claude plugin validate --strict` passes; one category installs locally | — |
| 5 | Validator | `tools/validate.py` (~100 lines), called by `build_map.py` | **Done** (`tools/validate.py`). Fails on broken pipeline reference, >1,024-char description, missing "Use when", name/folder mismatch | — |
| 6 | CI | `.github/workflows/validate.yml` (actions pinned by SHA) | **Done locally; push pending owner approval**. Runs validator and checks generated files are committed | **Approve push** |
| 7 | Premise test | `evals/premise/` tasks, subscriptions CSV + events CSV fixtures, hand-worked answers (spreadsheet), run notes | **Done 2026-12-02:** three rounds plus one method batch, $17.55 total; see `evals/premise/RESULTS-run*.md`. 12 tasks (6 economics, 6 growth) × 2 arms × 3 trials read and scored by hand; verdict per area | **Approve spend after estimate** |
| 8 | Leader conversations | private notes (not in repo) | 5 conversations logged | **Owner runs them** |
| 9 | Fix docs to match | README tagline, `CLAUDE.md` | **Done**. Consistent with vision and new layout | — |

## Not in S0 (deferred)

Registry rewrite, metadata migration to `metadata`, pipeline YAML, generated pipeline skills, map goal picker/command builder/configurator, `product-calc`, `experiments`, `metrics`, ledger, MCP server.

## Rules during implementation

- The published map keeps working; any builder change must reproduce it first.
- No push, tag, release or publish without the owner's approval.
- No benchmark run without a written cost estimate approved by the owner.
- Fictional data only.
