# Product Skills

**Claude Code skills for AI-native product teams, from discovery to growth.**

These are the working methods I use to discover, decide, design, build, ship and grow AI products, packaged as [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills) so an agent can apply them with the same rigor every time. Most of them started as internal agents at DuoAI, an AI-native learning startup I co-founded. They were rewritten here to be generic, with fictional examples (a made-up "Acme Learning") and no company data.

**[→ Explore the interactive map](https://geraldotomaz.github.io/product-skills/map/)** (or open [`map/index.html`](map/index.html) locally). It has three views:
- **Tree:** skills by category.
- **Flow:** lifecycle phase → category → skill.
- **Pipelines:** skills chained into workflows, with every human-approval gate marked ✋.

## What makes these different

- **Built for AI products:**
  - evals with LLM-as-judge and judge calibration (`llm-evals`);
  - Generative UI and chat-surface rules (`frontend-engineer`);
  - guardrails for tool-using agents (`ai-code-review`);
  - cost to serve in pricing (`pricing`).
- **Evidence over opinion.** Numbers carry their source, assumptions are labelled, and confidence levels are explicit (`product-analytics`, `market-mining`, `retention`).
- **Humans stay in charge.** Anything that publishes, sends, spends, deploys or changes prices stops for explicit approval.
- **One owner per concept.** Skills link to each other instead of repeating each other: pricing ↔ monetization, retention ↔ growth model, analytics ↔ CRO.

## Install

Start with one skill, see if it helps, then add more. Every skill works on its own.

**Claude Code (plugin, auto-updates):**

One plugin per category. Pick the ones you need (Claude Code 2.1.275 or later):

```text
/plugin install ai --marketplace geraldotomaz/product-skills
/plugin install design --marketplace geraldotomaz/product-skills
/plugin install growth --marketplace geraldotomaz/product-skills
/plugin install gtm --marketplace geraldotomaz/product-skills
/plugin install legal --marketplace geraldotomaz/product-skills
/plugin install product --marketplace geraldotomaz/product-skills
/plugin install research --marketplace geraldotomaz/product-skills
/plugin install review --marketplace geraldotomaz/product-skills
/plugin install engineering-extras --marketplace geraldotomaz/product-skills
```

`engineering-extras` holds stack-specific skills (Python/FastAPI, Next.js, Playwright); install it only if that is your stack.

On older versions, add the marketplace first, then install by name:

```text
/plugin marketplace add geraldotomaz/product-skills
/plugin install growth@product-skills
```

**Claude Code, Codex, Cursor and other agents ([`skills` CLI](https://github.com/vercel-labs/skills)):**

```bash
# one skill
npx skills add geraldotomaz/product-skills --skill pricing
# a few, for Codex
npx skills add geraldotomaz/product-skills --skill pricing --skill retention -a codex
```

**claude.ai and Claude Desktop:** zip one skill folder and upload it in Claude's settings, under Skills.

```bash
git clone https://github.com/geraldotomaz/product-skills.git
cd product-skills/skills/growth && zip -r pricing.zip pricing
```

Claude Code picks a skill up when your request matches its description. For example:
- "what should we charge for the Pro plan?" uses `pricing`;
- "review this PR before merge" uses `ai-code-review`;
- "is our Copilot getting better?" uses `llm-evals`.

Broad questions ("how engaged are our users?") often get answered without any skill. For analysis work where you want the skill's method and conventions applied every time, name the skill: "use the retention skill to …", or `/growth:retention …` in Claude Code. Our tests found that a skill changes the method the agent uses, not the accuracy of its arithmetic, and only when it is invoked (see `evals/premise/`).

## Skills

<!-- catalog:start -->
| Category | Skill | What it does |
|---|---|---|
| ai | [`llm-evals`](skills/ai/llm-evals/SKILL.md) | Designs, runs and gates evaluations for LLM features and agents: decides what belongs in unit tests versus evals, builds golden sets of multi-turn scenarios in YAML (personas, edge cases, adversarial turns, tool-call expectations), writes rubrics and LLM-as-judge prompts and calibrates them against human labels, runs repeated trials, compares runs against committed baselines with noise-aware thresholds, red-teams for prompt injection and data exfiltration, wires CI gates and production tracing, and writes an eval report ending in a ship / iterate / block decision. |
| design | [`design-system`](skills/design/design-system/SKILL.md) | Builds, documents, governs and enforces a product design system — design tokens in three tiers (primitive, semantic, component), light/dark and brand theming, component API design, accessibility built into components, documentation, contribution and governance, semantic versioning and deprecation, plus a gate mode that reviews a UI change against the system and separates hard violations (block) from soft ones (warn). |
| design | [`ui-designer`](skills/design/ui-designer/SKILL.md) | Visual interface design and review — hierarchy, type scale, spacing system, color and contrast in light and dark themes, layout and responsive grids, component states, motion that respects reduced-motion, data display, and a final polish checklist. |
| design | [`ux-designer`](skills/design/ux-designer/SKILL.md) | Designs and reviews user flows and interaction design — understanding the user and their job, mapping every step with all five states (empty, loading, partial, error, success), reducing cognitive load, designing decisions, forms and onboarding, writing microcopy, meeting WCAG 2.2 AA, and choosing AI interaction patterns (chat vs structured UI, showing uncertainty, confirming consequential actions, editable AI proposals, undo). |
| design | [`ux-research`](skills/design/ux-research/SKILL.md) | Plans, runs and synthesizes primary user research, working backwards from the product decision it must inform. |
| growth | [`conversion-optimization`](skills/growth/conversion-optimization/SKILL.md) | Audits and improves conversion on landing pages, pricing pages, signup flows, checkout and other forms. |
| growth | [`growth-model`](skills/growth/growth-model/SKILL.md) | Designs and analyzes a product's growth model as a system of loops that compound, not a linear funnel. |
| growth | [`monetization-strategy`](skills/growth/monetization-strategy/SKILL.md) | Designs and analyzes how a product captures value. |
| growth | [`pricing`](skills/growth/pricing/SKILL.md) | Sets and changes prices once the monetization model is chosen — value-based price points, tier ladders and fences, discount and annual-plan policy, regional pricing (purchasing-power and currency), price increases for existing customers (grandfathering, notice, communication), price tests (new-visitor A/B, geo, painted door, sales quotes), elasticity and a revenue-impact model that nets conversion, ARPU, churn and margin. |
| growth | [`product-analytics`](skills/growth/product-analytics/SKILL.md) | Runs product analysis end to end with any SQL warehouse, BI tool and event analytics product (GA4, Amplitude, Mixpanel and similar). |
| growth | [`retention`](skills/growth/retention/SKILL.md) | Diagnoses and improves what happens after signup - activation (choosing and validating an activation metric with a threshold sweep: PPV, NPV, risk ratio, odds ratio, phi), engagement (frequency, depth, tiers, feature adoption, user states), churn (cohort curves, Day N retention, voluntary vs involuntary churn, dunning, exit surveys) and resurrection (win-back versus natural return). |
| growth | [`saas-metrics-and-bizops`](skills/growth/saas-metrics-and-bizops/SKILL.md) | Business operations and finance analyst for SaaS and marketplace products. |
| gtm | [`gtm-marketing-lead`](skills/gtm/gtm-marketing-lead/SKILL.md) | Marketing execution lead. |
| gtm | [`positioning-and-messaging`](skills/gtm/positioning-and-messaging/SKILL.md) | Product marketing strategy. |
| gtm | [`seo-strategy-planner`](skills/gtm/seo-strategy-planner/SKILL.md) | Plans SEO as a business investment. |
| gtm | [`strategic-storytelling`](skills/gtm/strategic-storytelling/SKILL.md) | Builds persuasive narratives for internal and external audiences. |
| legal | [`legal-terms`](skills/legal/legal-terms/SKILL.md) | Audits, updates or drafts from scratch a product's Terms of Use (and flags what the Privacy Policy must match), grounded in evidence from the codebase about what the product actually does today and in current regulation (LGPD, Marco Civil, CDC, ECA Digital, GDPR, EU AI Act). |
| product | [`ai-product-manager`](skills/product/ai-product-manager/SKILL.md) | Acts as a senior product manager for AI-native products. |
| product | [`feature-strategic-review`](skills/product/feature-strategic-review/SKILL.md) | Runs a strategic review of an existing feature in several phases. |
| product | [`plan-initiative`](skills/product/plan-initiative/SKILL.md) | Plans a new initiative from idea to launch in up to eight phases with gates between them. |
| product | [`product-leadership`](skills/product/product-leadership/SKILL.md) | Product leadership at Director, VP and CPO level. |
| product | [`product-strategy`](skills/product/product-strategy/SKILL.md) | Builds and pressure-tests a product strategy end to end. |
| research | [`market-mining`](skills/research/market-mining/SKILL.md) | End-to-end secondary market research at scale — mine Reddit (via the Arctic Shift archive), YouTube comments and app-store reviews to map an ICP's pains, jobs-to-be-done, competitors and exact language, then synthesize into source reports, a comparative synthesis and an atomic-research insight base with confidence levels. |
| review | [`ai-code-review`](skills/review/ai-code-review/SKILL.md) | Reviews a pull request, branch or local diff as a merge gate for products that ship LLM features and AI-written code. |
| engineering (extra) | [`backend-engineer`](extras/engineering/backend-engineer/SKILL.md) | Implements and reviews backend features in a Python service stack (FastAPI, SQLAlchemy 2, Alembic, Celery/Redis, LLM calls through a provider wrapper) with production-grade guardrails — reuse-first search, strict typing, query budgets, safe migrations, background-job wiring checklists and tests that separate deterministic code from LLM behavior. |
| engineering (extra) | [`e2e-runner`](extras/engineering/e2e-runner/SKILL.md) | Writes, runs and maintains Playwright browser tests across three layers — UI integration with mocked APIs (PR-blocking), visual screenshot capture (informational) and real-stack E2E (critical journeys only) — routing each new scenario to the cheapest layer, enforcing i18n-tolerant selectors and auto-waiting, triaging flaky tests, and testing streamed AI chat and Generative UI components. |
| engineering (extra) | [`frontend-engineer`](extras/engineering/frontend-engineer/SKILL.md) | Builds and reviews web frontend features in Next.js (App Router), React and strict TypeScript with Tailwind — reuse-first components, every screen in all five states, data fetching through hooks, i18n, accessibility, and tests that actually cover component wiring. |
<!-- catalog:end -->

## Pipelines

Each pipeline in [`map/pipelines.json`](map/pipelines.json) is also a Claude Code command. Install the `pipelines` plugin plus the plugins whose skills the pipeline uses:

```text
/plugin install pipelines@product-skills
```

| Command | Pipeline | Plugins it uses |
|---|---|---|
| `/pipelines:idea-to-pr` | idea to merged PR | research, product, design, engineering-extras, ai, review |
| `/pipelines:strategy-to-roadmap` | strategy to roadmap | research, product, gtm |
| `/pipelines:discovery-to-positioning` | market discovery to positioning | research, design, product, gtm |
| `/pipelines:pricing-change` | pricing change | growth, legal, gtm |
| `/pipelines:launch-gtm` | launch and GTM | gtm |
| `/pipelines:growth-diagnosis` | growth diagnosis and conversion | growth |
| `/pipelines:code-review` | AI code review before merge | engineering-extras, ai, review |
| `/pipelines:terms-from-code` | terms of service from code | legal |

Add your context after the command, for example `/pipelines:growth-diagnosis signups are flat since March; data in ./exports`. The command runs the skills in order, passes each step's output to the next, saves every step to `pipeline-runs/<command>/`, and **stops at every ✋ gate** until you answer. Nothing that reaches users, spends money, merges or publishes happens without your approval.

The commands are generated from `map/pipelines.json`, so the map and the commands stay in sync. Regenerate the map and the catalog above after changing any skill:

```bash
python3 map/build_map.py
```

## Repository layout

```
skills/<category>/<skill>/SKILL.md   the skill (≤ ~300 lines)
skills/<category>/<skill>/references/ detail loaded only when needed
skills/<category>/<skill>/scripts/    helpers (market-mining only)
extras/engineering/                   stack-specific skills, not installed by default
.claude-plugin/marketplace.json       one Claude Code plugin per category
map/                                  interactive map + generator
tools/validate.py                     checks skills, pipelines and the marketplace (runs in CI)
docs/                                 strategy, architecture and evaluation plan
evals/                                evaluation tasks
```

Contributing with Claude Code? Read [CLAUDE.md](CLAUDE.md) first: it holds the format and content rules every skill follows.

## Credits

See [CREDITS.md](CREDITS.md). A few skills were adapted from agents I built together with the DuoAI engineering team.

## License

[MIT](LICENSE). Use, adapt and share. A link back is appreciated.
