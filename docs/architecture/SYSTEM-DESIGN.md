# System design

## Decision: one repository, independent parts

Stage names (S0–S4) follow `docs/strategy/PRODUCT-ROADMAP.md`.

Stay a **monorepo**. Each part can be adopted alone, but they are released together until a part has users who need its own release cadence.

Why not six repositories (skills, evals, generative-UI kit, analytics MCP, economics, awesome list):
- Stars, issues and contributors split six ways; each repo looks abandoned sooner.
- Cross-cutting changes (a metric definition used by a skill, the package and a benchmark) need one PR, not three.
- Two of the six are not justified: an "awesome" list adds no software, and a generative-UI kit has no link to the rest and competes with mature UI libraries.

Split a part out later only if it gets independent adoption (e.g. `product-calc` downloads with no skill installs) **and** its release cadence diverges.

## Layout

```
skills/<category>/<skill>/          knowledge layer (Agent Skills standard)
  SKILL.md, references/, scripts/
  evals/                            per-skill cases (S1)
pipelines/<name>.yaml               workflow definitions (S3; until then map/pipelines.json)
extras/engineering/                 stack-specific skills, not in the default install (S0)
packages/product-calc/              S2, only if the premise test justifies it
  product_calc/economics/           incl. pricing, AI cost-to-serve, growth accounting
  product_calc/evalstats/           absorbs evals/stats.py
  product_calc/experiments/         S4
  product_calc/metrics/             S4 (CSV/DuckDB)
  product_calc/mcp/                 optional, if Desktop users ask
ledger/schema/                      S4
evals/                              premise test (S0), stats.py and reports/ (S1)
tools/                              validate.py (S0); build_registry.py (S3)
map/                                static map (reads registry.json)
.claude-plugin/marketplace.json     generated: one plugin per category
docs/
```

## Layers

| Layer | Contents | Source of truth | Consumers |
|---|---|---|---|
| Knowledge | `SKILL.md` + references | the files | agents |
| Registry | `registry.json` (generated) | skill frontmatter + `pipelines/*.yaml` | map, marketplace.json, README catalog, validator |
| Execution | `product-calc` | Python code + tests | skills (via CLI/MCP), notebooks, users |
| Orchestration | pipeline YAML + generated pipeline skills | `pipelines/*.yaml` | agents (any), Claude Code workflows (optional) |
| Experience | map, README, docs | registry + docs | people |
| Evidence | per-skill cases, stats, reports | `skills/*/evals`, `evals/reports` | people, CI |

Data flows one way: **files → `tools/build_registry.py` → `registry.json` → map, marketplace, README.** Nothing is edited in two places.

## How the parts connect without requiring each other

- A skill **mentions** `product-calc` as the preferred way to compute ("if the `product-calc` MCP tools or CLI are available, use them; otherwise show the formula and compute step by step"). The skill works without the package.
- `product-calc` has no knowledge of skills. It is a normal library.
- Pipelines reference skills by name; the validator ensures they exist.
- The ledger schema is optional; pipelines can emit records when the user opts in.

## Runtime choices

| Concern | Choice | Why |
|---|---|---|
| Language for `product-calc` | Python ≥3.10 | SciPy/statsmodels for validated stats; analysts use Python; FastMCP is mature; `uvx` makes it as easy to run as `npx` |
| Core dependencies | `economics`: stdlib only. `experiments`: SciPy. `metrics`: DuckDB (optional extra). `mcp`: `mcp`/FastMCP (optional extra) | Install only what you use: `pip install product-calc[stats,metrics,mcp]` |
| Map | Keep static HTML + vanilla JS | Works on GitHub Pages, no build chain, nothing to break |
| Orchestration | No engine. Pipeline skill (portable) + optional Claude Code workflow per gated stage | Existing runtimes already do execution and approvals |
| Distribution | Plugin marketplace, `npx skills add`, zip upload for claude.ai/Desktop, PyPI (if S2) | All exist; we add files, not tools |

## What is explicitly out

- A custom installer CLI (see `CLI-DESIGN.md`).
- A workflow engine or server.
- A hosted backend, accounts, or storing user API keys.
- Vendor analytics connectors.
- Telemetry.
