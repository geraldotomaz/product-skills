# User segments

## Primary: the hands-on product leader at an AI-native company

- **Who:** Head of Product, Director, VP or founder-PM at a seed-to-growth startup shipping LLM features. Uses Claude for analysis and planning, in a coding agent (Claude Code, Codex, Cursor) **or in claude.ai / Claude Desktop**, which accept uploaded skills. Size of this group is unverified: five conversations in S0 confirm or reject it.
- **Jobs:**
  - Make pricing, packaging and investment decisions with numbers they can defend to a CEO or board.
  - Decide whether an AI feature is good enough to ship and what it costs to serve.
  - Run a repeatable product process (strategy → roadmap → launch → growth review) without a big team.
- **Pains today:**
  - Agents produce confident numbers that are wrong or use inconsistent definitions (NRR vs GRR, churn).
  - Generic PM prompts give generic output; no way to tell if a skill helped.
  - Workflows that publish, send or change prices need human checkpoints.
- **Success looks like:** a correct unit-economics or pricing analysis in minutes, with formulas and assumptions they can paste into a board memo.

## Secondary

| Segment | Why they come | What they use |
|---|---|---|
| **AI engineers and tech leads** building LLM features | Evals that go beyond accuracy: cost per successful task, judge calibration | `llm-evals`, `ai-code-review`, eval templates, stats script |
| **Growth and data analysts** | Experiment planning and readouts without a platform; metric definitions | `product-calc` experiments and metrics; `product-analytics`, `retention` |
| **Individual PMs** | Strategy, discovery, PRDs | Skills only. Well served by larger repos; not our core |
| **Skill authors and agent builders** | A method to prove their skills work | Benchmark methodology, stats script, case format |

## Fallback primary segment

If the S0 conversations do not confirm leaders as users: **technical founders and growth analysts**, who already work in code and notebooks.

## Not targeted

- Enterprise PMOs that need hosted portfolio software.
- PMs who use no Claude surface that supports skills.
- Teams wanting an experimentation or analytics *platform* (GrowthBook, PostHog, Amplitude already exist).

## How we will know we are serving the primary segment

- Issues and discussions come from people asking about pricing, economics, evals and pipelines, not about adding more generic PM templates.
- `product-calc` is installed and its MCP tools are called (downloads; no telemetry).
- Pipelines are referenced in issues or forks are customized.
