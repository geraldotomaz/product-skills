# Security

## Threat model

| Risk | Where | Default and control |
|---|---|---|
| **Prompt injection via data** | Skills that read web pages, reviews, transcripts, CSVs | Skills state that fetched and user-supplied content is data, never instructions. Pipelines never let a data step trigger a consequential step without a gate |
| **Untrusted skill text** | Users installing our skills; contributors adding skills | Skills are plain Markdown reviewed in PRs. Validator flags instructions to run shell commands, fetch URLs or read credentials outside a documented `scripts/` folder |
| **Malicious scripts** | `skills/*/scripts`, future contributions | Stdlib preferred; no install hooks; no `curl | sh`; scripts read config files and env vars only; CODEOWNERS review required for any `scripts/` change |
| **Supply chain** | `product-calc` dependencies, GitHub Actions | Minimal deps (SciPy, optional DuckDB/MCP); lock file; Dependabot; actions pinned to commit SHAs; PyPI **trusted publishing** (no stored tokens); signed tags |
| **Excessive tool permissions** | MCP server | Read-only; local files only, inside a directory the user passes; no network; no shell; no writes except to an explicit `--out` path |
| **API key exposure** | Benchmarks, examples, map | Keys only from env vars; never in files, logs or reports. The map never asks for keys; nothing runs in the browser that needs one |
| **Sensitive data leakage** | Fixtures, examples, reports | Fictional data only ("Acme Learning"). Validator blocks a list of real company names, private emails and secret patterns. Reports publish transcripts only from fixture data |
| **Unsafe code execution** | Agent running `product-calc` | Pure functions; no `eval`, no pickle loading, CSV parsing via stdlib/DuckDB with type checks |
| **Filesystem access** | Scripts, MCP | Paths resolved and confined to the given root; refuse symlinks out of it |
| **Unauthorized external requests** | `market-mining` scripts | Only documented public endpoints; respect rate limits; stop on 403/429; no scraping behind logins |
| **Unexpected LLM cost** | Benchmarks, pipelines | `--max-cost-usd` on every benchmark run; cost estimate printed and confirmed before running; pipelines declare advisory budgets |

## Safe defaults

- Nothing publishes, sends, spends, deploys or changes prices without an explicit human gate.
- No telemetry anywhere in the project.
- Read-only by default for every executable tool.
- Optional features are opt-in extras (`[mcp]`, `[metrics]`).

## Governance

- `SECURITY.md` at the repo root with a private reporting channel (GitHub private vulnerability reporting).
- Branch protection on `main`; required checks: validate, tests, `claude plugin validate --strict`.
- CODEOWNERS on `scripts/`, `packages/`, `.github/`.
- Releases from tags only; changelog generated from conventional commits.

## Content and licensing

- No proprietary code, customer data or confidential information from any employer or client, past or present.
- Work adapted from a company (currently three skills from DuoAI team agents, see `CREDITS.md`) is published only with that company's permission (granted by DuoAI on 2026-12-01 for the three skills), or rewritten clean-room.
- Methods may be applied; course or vendor text is never copied; sources of adapted work are credited in `CREDITS.md`.
- Third-party code keeps its license and attribution; no copyleft code in the MIT package.
