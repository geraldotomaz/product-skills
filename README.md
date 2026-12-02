# Product Skills

**Claude Code skills for AI-native product teams, from discovery to growth.**

These are the working methods I use to discover, decide, design, build, ship and grow AI products, packaged as [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills) so an agent can apply them with the same rigor every time. Most of them started as internal agents at DuoAI, an AI-native learning startup I co-founded. They were rewritten here to be generic, with fictional examples (a made-up "Acme Learning") and no company data.

**Explore the interactive map:** open [`map/index.html`](map/index.html) locally, or the GitHub Pages version once it is enabled. It has three views:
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

```bash
git clone https://github.com/geraldotomaz/product-skills.git
# all skills, for every project:
cp -R product-skills/skills/*/* ~/.claude/skills/
# or only some, for one project:
cp -R product-skills/skills/growth/pricing your-project/.claude/skills/
```

Claude Code picks a skill up when your request matches its description. For example:
- "what should we charge for the Pro plan?" uses `pricing`;
- "review this PR before merge" uses `ai-code-review`;
- "is our Copilot getting better?" uses `llm-evals`.

## Skills

<!-- catalog:start -->
| Category | Skill | What it does |
|---|---|---|
| ai | [`llm-evals`](skills/ai/llm-evals/SKILL.md) | Designs, runs and gates evaluations for LLM features and agents: decides what belongs in unit tests versus evals, builds golden sets of multi-turn scenarios in YAML (personas, edge cases, adversarial turns, tool-call expectations), writes rubrics and LLM-as-judge prompts and calibrates them against human labels, runs repeated trials with cost, latency and trace capture, compares runs against committed baselines with noise-aware thresholds, red-teams for prompt injection and data exfiltration, wires CI gates and production tracing, and writes an eval report ending in a ship / iterate / block decision. |
| design | [`design-system`](skills/design/design-system/SKILL.md) | Builds, documents, governs and enforces a product design system — design tokens in three tiers (primitive, semantic, component), light/dark and brand theming, component API design, accessibility built into components, documentation, contribution and governance, semantic versioning and deprecation, plus a gate mode that reviews a UI change against the system and separates hard violations (block) from soft ones (warn). |
| design | [`ui-designer`](skills/design/ui-designer/SKILL.md) | Visual interface design and review — hierarchy, type scale, spacing system, color and contrast in light and dark themes, layout and responsive grids, component states, motion that respects reduced-motion, data display, and a final polish checklist. |
| design | [`ux-designer`](skills/design/ux-designer/SKILL.md) | Designs and reviews user flows and interaction design — understanding the user and their job, mapping every step with all five states (empty, loading, partial, error, success), reducing cognitive load, designing decisions, forms and onboarding, writing microcopy, meeting WCAG 2.2 AA, and choosing AI interaction patterns (chat vs structured UI, showing uncertainty, confirming consequential actions, editable AI proposals, undo). |
| design | [`ux-research`](skills/design/ux-research/SKILL.md) | Plans, runs and synthesizes primary user research, working backwards from the product decision it must inform. |
| engineering | [`backend-engineer`](skills/engineering/backend-engineer/SKILL.md) | Implements and reviews backend features in a Python service stack (FastAPI, SQLAlchemy 2, Alembic, Celery/Redis, LLM calls through a provider wrapper) with production-grade guardrails — reuse-first search, strict typing, query budgets, safe migrations, background-job wiring checklists and tests that separate deterministic code from LLM behavior. |
| engineering | [`e2e-runner`](skills/engineering/e2e-runner/SKILL.md) | Writes, runs and maintains Playwright browser tests across three layers — UI integration with mocked APIs (PR-blocking), visual screenshot capture (informational) and real-stack E2E (critical journeys only) — routing each new scenario to the cheapest layer, enforcing i18n-tolerant selectors and auto-waiting, triaging flaky tests, and testing streamed AI chat and Generative UI components. |
| engineering | [`frontend-engineer`](skills/engineering/frontend-engineer/SKILL.md) | Builds and reviews web frontend features in Next.js (App Router), React and strict TypeScript with Tailwind — reuse-first components, every screen in all five states, data fetching through hooks, i18n, accessibility, and tests that actually cover component wiring. |
| growth | [`conversion-optimization`](skills/growth/conversion-optimization/SKILL.md) | Audits and improves conversion on landing pages, pricing pages, signup flows, checkout and other forms. |
| growth | [`growth-model`](skills/growth/growth-model/SKILL.md) | Designs and analyzes a product's growth model as a system of loops that compound, not a linear funnel. |
| growth | [`monetization-strategy`](skills/growth/monetization-strategy/SKILL.md) | Designs and analyzes how a product captures value. |
| growth | [`pricing`](skills/growth/pricing/SKILL.md) | Sets and changes prices once the monetization model is chosen — value-based price points, tier ladders and fences, discount and annual-plan policy, regional pricing (purchasing-power and currency), price increases for existing customers (grandfathering, notice, communication), price tests (new-visitor A/B, geo, painted door, sales quotes), elasticity and a revenue-impact model that nets conversion, ARPU, churn and margin. |
| growth | [`product-analytics`](skills/growth/product-analytics/SKILL.md) | Runs product analysis end to end with any SQL warehouse, BI tool and event analytics product (GA4, Amplitude, Mixpanel and similar). |
| growth | [`retention`](skills/growth/retention/SKILL.md) | Diagnoses and improves what happens after acquisition - activation (setup, first value, habit, and validating an activation metric), engagement (frequency, depth and breadth, engagement loops, feature adoption, and a new/current/at-risk/dormant/resurrected user state model), churn diagnosis (cohort curves, flattening vs decaying, segmented curves, leading indicators, voluntary vs involuntary churn including failed payments and dunning, exit surveys) and resurrection (why people come back, triggers, offers, and separating natural from induced return). |
| growth | [`saas-metrics-and-bizops`](skills/growth/saas-metrics-and-bizops/SKILL.md) | Business operations and finance analyst for SaaS and marketplace products. |
| gtm | [`gtm-marketing-lead`](skills/gtm/gtm-marketing-lead/SKILL.md) | Marketing execution lead. |
| gtm | [`positioning-and-messaging`](skills/gtm/positioning-and-messaging/SKILL.md) | Product marketing strategy. |
| gtm | [`seo-strategy-planner`](skills/gtm/seo-strategy-planner/SKILL.md) | Plans SEO as a business investment. |
| gtm | [`strategic-storytelling`](skills/gtm/strategic-storytelling/SKILL.md) | Builds persuasive narratives for internal and external audiences. |
| learning | [`behavioral-designer`](skills/learning/behavioral-designer/SKILL.md) | Designs and reviews habit and progress mechanics for learning products (challenges, streaks, progress displays, badges, completion moments, reminder emails and banners) using Fogg's B=MAP, Self-Determination Theory as an ethical floor, Goal Gradient, Zeigarnik, Peak-End and tightly limited loss aversion, with a hard 'never punish absence' doctrine. |
| learning | [`community-designer`](skills/learning/community-designer/SKILL.md) | Designs and audits the structure of an expert-led learning community (which rooms or channels exist, what each is for, one ritual per room, roles, member-directory tags and matching pairs) using McMillan & Chavis sense of community as the rubric, Wenger's communities of practice, lifecycle-stage sizing and a lurker-safe 90-9-1 lens, always in the expert's own vocabulary. |
| learning | [`community-engagement`](skills/learning/community-engagement/SKILL.md) | Keeps an expert-led learning community alive: writes weekly engagement agendas, discussion prompts, ritual scripts, celebrations and recaps in the expert's voice; diagnoses silent rooms before prescribing; and designs ethical reactivation, using Fogg's B=MAP, Self-Determination Theory, a 90-9-1 segment plan, cooperation motivators and a 'would the member endorse this?' test. |
| learning | [`instructional-designer`](skills/learning/instructional-designer/SKILL.md) | Designs and QA-reviews AI-generated learning paths that turn an expert's existing content (video transcripts, course outlines, persona prompts) into short, interactive lessons in the expert's own voice, applying adult-learning science invisibly (andragogy, Gagne's 9 events within a step, Kolb's spiral between steps, anti-dropout rules, stimulus diversity). |
| legal | [`legal-terms`](skills/legal/legal-terms/SKILL.md) | Audits, updates or drafts from scratch a product's Terms of Use (and flags what the Privacy Policy must match), grounded in evidence from the codebase about what the product actually does today and in current regulation (LGPD, Marco Civil, CDC, ECA Digital, GDPR, EU AI Act). |
| product | [`ai-product-manager`](skills/product/ai-product-manager/SKILL.md) | Acts as a senior product manager for AI-native products. |
| product | [`feature-strategic-review`](skills/product/feature-strategic-review/SKILL.md) | Runs a strategic review of an existing feature in several phases. |
| product | [`plan-initiative`](skills/product/plan-initiative/SKILL.md) | Plans a new initiative from idea to launch in up to eight phases with gates between them. |
| product | [`product-leadership`](skills/product/product-leadership/SKILL.md) | Product leadership at Director, VP and CPO level. |
| product | [`product-strategy`](skills/product/product-strategy/SKILL.md) | Builds and pressure-tests a product strategy end to end. |
| research | [`market-mining`](skills/research/market-mining/SKILL.md) | End-to-end secondary market research at scale — mine Reddit (via the Arctic Shift archive), YouTube comments and app-store reviews to map an ICP's pains, jobs-to-be-done, competitors and exact language, then synthesize into source reports, a comparative synthesis and an atomic-research insight base with confidence levels. |
| review | [`ai-code-review`](skills/review/ai-code-review/SKILL.md) | Reviews a pull request, branch or local diff as a merge gate for products that ship LLM features and AI-written code. |
<!-- catalog:end -->

## Pipelines

Pipelines are defined in [`map/pipelines.json`](map/pipelines.json):
- idea to merged PR;
- strategy to roadmap;
- market discovery to positioning;
- pricing change;
- launch and GTM;
- growth diagnosis and conversion;
- AI learning experience;
- AI code review before merge;
- terms of service from code.

Regenerate the map and the catalog above after changing any skill:

```bash
python3 map/build_map.py
```

## Repository layout

```
skills/<category>/<skill>/SKILL.md   the skill (≤ ~300 lines)
skills/<category>/<skill>/references/ detail loaded only when needed
skills/<category>/<skill>/scripts/    helpers (market-mining only)
map/                                  interactive map + generator
```

## Credits

See [CREDITS.md](CREDITS.md). A few skills were adapted from agents I built together with the DuoAI engineering team.

## License

[MIT](LICENSE). Use, adapt and share. A link back is appreciated.
