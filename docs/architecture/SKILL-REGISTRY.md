# Skill registry

## Goal

One generated `registry.json` feeds the map, the README catalog, the plugin marketplace file and the validator. Humans edit only skill frontmatter and pipeline YAML.

## Source fields (in each `SKILL.md`)

Keep to the Agent Skills standard so every agent can load the skills. Standard fields: `name`, `description`, `license`, `compatibility`, `metadata` (string → string), `allowed-tools`. Our extra data goes in `metadata`, as strings:

```yaml
---
name: pricing
description: Sets and changes prices once the monetization model is chosen ... Use when ...
license: MIT
metadata:
  version: "1.1.0"
  category: growth
  phase: Grow
  requires: "monetization-strategy"          # comma-separated skill names
  recommends: "saas-metrics-and-bizops,product-analytics"
  inputs: "current price list; plan usage or revenue data (optional)"
  outputs: "pricing recommendation memo; revenue-impact model"
  tools: "product-calc:econ"                  # executable tools it can call
  maturity: "beta"                            # experimental | beta | stable
  evals: "skills/growth/pricing/evals"        # empty until cases exist
---
```

Migration: today `version` is top-level. Move it to `metadata.version` (verify that `claude plugin validate --strict` accepts both before changing).

## Generated `registry.json`

```json
{
  "schema": 1,
  "generated_from": "<git sha>",
  "skills": [{
    "name": "pricing", "category": "growth", "phase": "Grow",
    "version": "1.1.0", "maturity": "beta",
    "description": "...", "path": "skills/growth/pricing/SKILL.md",
    "requires": ["monetization-strategy"], "recommends": ["..."],
    "mentions": ["..."],               "inputs": "...", "outputs": "...",
    "tools": ["product-calc:econ"], "references": ["pricing-math.md"],
    "evals": {"cases": 0, "last_report": null},
    "pipelines": ["pricing-change"], "lines": 102
  }],
  "pipelines": [ ... from pipelines/*.yaml ... ],
  "categories": { "growth": {"label": "Growth", "colour": "#...", "phase": "Grow"} },
  "goals": [ ... see map proposal ... ]
}
```

`mentions` stays inferred from text (as today); `requires` is declared and validated.

## Validation (`tools/validate.py`, runs in CI)

Errors:
- `name` matches the folder, ≤64 chars, kebab-case.
- `description` present, contains "Use when", ≤1,024 chars.
- Every `requires`, `recommends` and pipeline step names an existing skill; no cycles in `requires`.
- No broken relative links to `references/`.
- `SKILL.md` ≤ 300 lines (warning at 250).
- No secrets patterns, no private emails, no banned terms list (company names kept out of the repo).

Warnings:
- `maturity: stable` without eval cases.
- Skill not in any pipeline and not mentioned by any other skill.

## Generated outputs

| Output | From |
|---|---|
| `map/index.html` | registry |
| README catalog block | registry |
| `.claude-plugin/marketplace.json` (one plugin per category, plus pipeline plugins) | registry |
| `skills/pipelines/*/SKILL.md` | `pipelines/*.yaml` |

`tools/build_registry.py` replaces `map/build_map.py` (same zero-dependency approach plus a tiny YAML subset parser, or PyYAML as the only build dependency).
