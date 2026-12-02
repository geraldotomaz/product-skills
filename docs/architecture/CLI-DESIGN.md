# CLI design

## Recommendation: no installer CLI. One calculation CLI.

### Installer: use what exists

Every proposed install command is already covered:

| Proposed | Already available |
|---|---|
| `product-skills list / search / info` | `npx skills find`, `npx skills add owner/repo --list` (UNVERIFIED flag name), the map |
| `install <skill>` | `npx skills add geraldotomaz/product-skills --skill pricing` |
| `install <category>` | `npx skills add geraldotomaz/product-skills --skill 'growth/*'` (glob support confirmed; exact pattern to verify) or `/plugin install growth@product-skills` |
| `install` for Codex, Cursor, others | `npx skills add ... -a codex` / `-a cursor`; native `codex plugin`, `gemini skills install` |
| Local vs global | `npx skills add ... -g` |
| Version pinning, update, lock | `owner/repo@v1.2.0`, `npx skills update`, `skills-lock.json` |
| Dependencies | Claude Code `plugin.json` `dependencies` |
| `validate` | `claude plugin validate --strict` + our `tools/validate.py` |

Vercel's `skills` CLI has ~22M monthly npm downloads and already reads our `skills/<category>/<skill>` layout. A wrapper would add maintenance and a supply-chain surface for little gain.

**The only unmet need is "install a pipeline".** It is solved without a CLI:
- Each pipeline is generated as an **orchestrator skill** (`skills/pipelines/<name>/SKILL.md`) listing its steps; installing it is `npx skills add ... --skill pipeline-pricing-change`.
- The map's **command builder** prints the exact `npx skills add ... --skill a --skill b` line for a pipeline or goal.
- For Claude Code, a plugin per pipeline with `dependencies` on the category plugins.

Revisit a CLI only if (a) users ask for pipeline installs that the above cannot express, and (b) it can be a thin wrapper over the `skills` programmatic API.

### Calculation CLI: `product-calc`

This is where a CLI earns its place: deterministic computations runnable by a person or an agent.

```bash
uvx product-calc econ nrr --start-mrr 100000 --expansion 12000 --contraction 3000 --churn 5000
uvx product-calc econ bridge subscriptions.csv --period 2026-11
uvx product-calc econ ai-cost usage.csv --prices prices.yaml --plan-revenue plans.yaml
uvx product-calc ab plan --baseline 0.042 --mde-rel 0.05 --power 0.8
uvx product-calc ab analyze --control 1200/30000 --variant 1310/30100
uvx product-calc metrics retention events.csv --kind n_day --days 1,7,30
uvx product-calc evals compare runs.json
uvx product-calc mcp            # start the optional MCP server (stdio)
```

Design rules:
- Output: human-readable table by default; `--json` for agents. JSON always has `value`, `formula`, `inputs`, `assumptions`, `warnings`, `version`.
- Inputs: flags for scalars, CSV/YAML for tables; column names configurable (`--map customer_id=account`).
- No network access, no credentials, no writes except `--out`.
- Errors name the field and the fix (`--baseline must be a rate between 0 and 1; got 4.2 (did you mean 0.042?)`).
- Exit codes: 0 ok, 1 invalid input, 2 computation warning treated as error with `--strict`.
- Tests: every command has golden-output tests; stats cross-checked against statsmodels and gbstats reference values.
