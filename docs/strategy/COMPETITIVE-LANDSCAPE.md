# Competitive landscape

Checked 2026-12-01. Star and download counts are as seen on that date via the GitHub and npm APIs; they move fast and are shown only to compare orders of magnitude. Items marked UNVERIFIED could not be confirmed.

## 1. Distribution: the problem is solved

| Project | What it does | Adoption | Implication |
|---|---|---|---|
| **Agent Skills standard** (agentskills.io, github.com/agentskills/agentskills, Apache-2.0) | Open `SKILL.md` format created by Anthropic; required `name` (≤64 chars) and `description` (≤1,024 chars); optional `license`, `compatibility`, `metadata` (string map), `allowed-tools` (experimental). No `dependencies` or top-level `version` field | ~27.8k★; client list of ~47 agents incl. Claude Code, Codex, Cursor, Copilot, Gemini CLI, OpenCode | Our skills already follow it. Move non-standard fields into `metadata` |
| **Vercel `skills` CLI** (`npx skills add owner/repo`, MIT) | Installs skills into dozens of agents; subset by `--skill` or glob; version pin `@tag`; global/local; lock file with hashes; `find/list/update/remove`; programmatic API | ~41.6k★; ~22M npm downloads in Nov 2026 | **Already supports our `skills/<category>/<skill>/` layout.** Building our own installer would duplicate it. No skill-to-skill dependencies or pipelines. Telemetry on by default |
| **Claude Code plugin marketplaces** (`/plugin marketplace add owner/repo`) | `.claude-plugin/marketplace.json` + per-plugin `plugin.json` with `version`, `dependencies`, `experimental.evals`; `claude plugin validate --strict` | Official directory anthropics/claude-plugins-official ~48.9k★ | Native install + auto-update for Claude Code. Category folders must be listed per plugin; one plugin per category is the common pattern |
| Codex / Copilot / Gemini plugin installers | Each agent now has its own install command | — | Document them; do not wrap them |
| skills.sh, SkillsMP, other directories | Discovery and ranking | skills.sh shows install rankings (metric undefined) | Submit listings; they are discovery channels, not competitors |

## 2. Product-management skill repos: crowded at the individual-PM level

| Repo | ★ | License | Shape | Executable / evidence |
|---|---|---|---|---|
| phuryn/pm-skills | ~28.4k | MIT | 72 skills, 9 domain plugins, slash commands | Validator + tests, tagged releases |
| alirezarezvani/claude-skills | ~30.8k | MIT | Broad, has a product category | Claims per-skill testing (UNVERIFIED) |
| deanpeters/Product-Manager-Skills | ~8.2k | CC BY-NC-SA | 95 skills, 6 lifecycle bundles | Shell tests, zip releases |
| mohitagw15856/pm-claude-skills | ~1.6k | MIT | ~1,400 skills, very broad | **Own CLI** `npx pm-claude-skills add/doctor` |
| RefoundAI/lenny-skills | ~1.5k | MIT | 86 skills from a podcast archive | None |
| product-on-purpose/pm-skills | ~850 | Apache-2.0 | 68 skills + 10 `/workflow-*` orchestrations, docs site, MCP server | Release automation, **advisory output-eval CI** |
| SpaceZephyr/pm-skills | ~1.2k | none | 23 skills | `evals.json` for a few |
| amplitude/builder-skills | ~170 | — | 62 skills in 8 category plugins | Vendor-backed |

**What this means:**
- Another catalogue of 100 PM skills will not stand out; the leaders already have tens of thousands of stars.
- Almost nobody proves their skills work. Only two repos have any output evals, and neither publishes with/without results.
- Workflows exist (product-on-purpose), but approval gates between steps and a portable pipeline format do not.
- Coverage of **product leadership** (Director/VP/CPO) and **AI-product economics** is thin.

## 3. Evaluation frameworks: integrate, do not rebuild

| Tool | ★ | License | Use for us |
|---|---|---|---|
| `claude plugin eval` (official, Claude Code) | — | — | **Runner for skill uplift.** Built-in with/without-plugin ablation, sandboxing, 6 grader types, judge votes, cost cap, JSON output, CI exit codes. No confidence intervals |
| Anthropic skill-creator (benchmark mode) | — | — | Authoring aid; blind A/B comparator. Different file format from plugin eval |
| promptfoo | ~27.9k | MIT | Cross-agent replication (Claude Agent SDK, Codex SDK, OpenCode), `skill-used` assertions. Being acquired by OpenAI (announced 2026-03) |
| Inspect AI (UK AISI) | ~3.4k | MIT | Rigorous published benchmark (epochs, sandboxes, Claude Code agent) |
| DeepEval | ~19.8k | Apache-2.0 | Pytest-style evals for Python teams building AI features |
| Ragas | ~16.5k | Apache-2.0 | RAG metrics only |
| Langfuse / Arize Phoenix | ~38k / ~12.5k | MIT core / non-OSI (UNVERIFIED) | Production tracing; point to them |
| OpenAI Evals | ~19.8k | — | Stale; skip |

**Research on skills (coding tasks only):** SkillsBench (arXiv:2602.12670), SWE-Skills-Bench (arXiv:2603.15401) and a study of AGENTS.md files (arXiv:2602.11988) find uplift that is uneven, sometimes negative, and lower for long "comprehensive" skills. **No benchmark covers open-ended product work.**

## 4. Orchestration: do not build an engine

| Option | ★ | Fit |
|---|---|---|
| Claude Code native (subagents, hooks, headless `claude -p`, saved dynamic workflows) | — | Enough for pipelines. Workflows cannot pause mid-run for input, so each gated stage is its own run |
| Claude Agent SDK | Py ~8.7k (MIT) | `canUseTool` callback gives approval checkpoints in a script |
| LangGraph | ~45.7k (MIT) | Mature, checkpointing and `interrupt()`; adds a framework most PMs do not need |
| CrewAI | ~61.4k (MIT) | Role-based crews; less deterministic |

## 5. Executable product libraries

| Area | Mature options | Real gap |
|---|---|---|
| **Experiment statistics** | GrowthBook gbstats (MIT; PyPI package last released 2024-06), Spotify Confidence (Apache-2.0, slow), statsmodels/SciPy (low level). Eppo and Statsig have no open stats engine | No agent-friendly calculator: plain inputs (counts, rates), SRM and peeking guardrails, results that carry formula + assumptions + warnings |
| **Subscription and AI economics** | ChartMogul, Baremetrics, Stripe MCPs only work on data inside those products; `lifetimes` archived; `saas-metrics` (PyPI) is a 0★ newcomer; nothing on npm | Gap in SaaS metrics: no vendor-neutral, documented, tested library for MRR bridge, GRR vs NRR, CAC payback on gross margin, LTV variants, pricing what-ifs. AI token cost tooling exists (LiteLLM, tokencost, Langfuse); per-plan cost-to-serve and margin is the narrower gap. Whether agents need a library at all (they can write pandas) is tested first |
| **Product analytics access** | Official hosted MCPs from Amplitude, Mixpanel, PostHog (PostHog has funnels, retention, lifecycle, SQL); generic Postgres MCPs (crystaldba ~3.5k★, dbhub ~4k★, Google MCP Toolbox ~17k★); Retentioneering (path analysis, beta MCP) | Narrow: defined metric functions (activation, windowed funnels, N-day vs unbounded retention) over CSV/DuckDB. **Do not build vendor connectors** |
| **Market intelligence** | Web search/fetch built into agents; many scraping MCPs | Low moat. Keep as skills; our `market-mining` scripts are enough |

## 6. Where this project can win

1. **Evidence.** The first PM skill library to publish with/without benchmarks on product tasks with confidence intervals and listed regressions (output-eval CI exists elsewhere, e.g. product-on-purpose; published uplift does not).
2. **Rigorous definitions, numbers by code if needed.** A definitions reference first; a small, tested Python package for subscription + AI unit economics and experiment statistics, usable from a notebook, a CLI or an MCP server, every result carrying its formula and assumptions.
3. **Gated pipelines.** Portable workflows whose human approval steps are explicit, in a format any agent can follow.
4. **Leadership depth.** Director/VP/CPO skills (strategy, portfolio, operating cadence) rather than more PM templates.

## 7. What not to compete on

- Installer/CLI (Vercel `skills`, plugin marketplaces).
- Eval runners and red-team generators (plugin eval, promptfoo, Inspect AI).
- Workflow engines (Claude Code, Agent SDK, LangGraph).
- Analytics connectors (vendor MCPs).
- Skill count.
