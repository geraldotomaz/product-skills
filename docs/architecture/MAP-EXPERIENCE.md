# Map: from discovery to "what do I install and run"

The map stays a static page on GitHub Pages, reading `registry.json`. No backend, no API keys, nothing executed in the browser.

## Keep

- **Tree**, **Flow** and **Pipelines** views as they are, now reading the registry.
- Search and the detail panel.

## Add (S3, only if users ask for pipelines; in this order)

### 1. Goal picker (entry point)

A first screen: "What are you trying to do?" with 8–10 goals:

| Goal | Pipeline | Key skills | Tools |
|---|---|---|---|
| Launch a new product | launch | positioning-and-messaging, gtm-marketing-lead, strategic-storytelling | — |
| Define product strategy | strategy-to-roadmap | product-strategy, product-leadership | — |
| Improve activation | growth-diagnosis | retention, product-analytics, conversion-optimization | metrics |
| Reduce churn | growth-diagnosis | retention, saas-metrics-and-bizops | metrics, econ |
| Optimize pricing | pricing-change | monetization-strategy, pricing, saas-metrics-and-bizops | econ |
| Evaluate an AI product | ai-feature-to-pr | llm-evals, ai-code-review | evalstats |
| Analyze business performance | board-update | saas-metrics-and-bizops, strategic-storytelling | econ |
| Build an AI feature | ai-feature-to-pr | ai-product-manager, backend-engineer, frontend-engineer, llm-evals | — |
| Review code before merge | ai-code-review | ai-code-review | — |
| Market research | market-discovery | market-mining, positioning-and-messaging | — |

Goals live in the registry (`goals` array), so the map and docs share them.

### 2. Command builder

For the selected goal, pipeline or set of skills, show ready-to-copy commands:

```bash
npx skills add geraldotomaz/product-skills --skill pricing --skill monetization-strategy --skill saas-metrics-and-bizops
/plugin marketplace add geraldotomaz/product-skills
/plugin install growth@product-skills
uvx product-calc --help
```

Tabs per agent: Claude Code, Codex, Cursor, other.

### 3. Pipeline configurator

- Start from a curated pipeline; add or remove skills; reorder; insert gates.
- Live checks: missing `requires`, a consequential step without a gate, inputs nobody provides.
- Shows each step's inputs and outputs.
- **Export:** pipeline YAML (download) and the install command.
- **Save:** browser `localStorage` only.
- **Share:** the configuration encoded in the URL fragment (`#p=...`). It contains skill names only, never user data, and the fragment is not sent to the server.

### 4. Evidence badges (after the first S1 benchmark)

Each skill card shows maturity and, if a benchmark exists, "Δ +x (CI a–b), n tasks, regressions r" with a link to the report. Skills with no evidence say so.

## Execution stays local

Running a pipeline happens in the user's agent, not in the browser. The map's job ends at "here is what to install and the YAML to follow".
