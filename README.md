# Product Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-28-blue)](#the-skills)

**28 skills** that let your AI agent do product work the way an experienced product team would: discovery, strategy, design, evals, launch and growth, with AI products in mind. They work in Claude Code, claude.ai, Claude Desktop, Codex, Cursor and any agent that reads `SKILL.md`.

They are the working methods I use to build AI products. Most started as internal agents at DuoAI, an AI-native learning startup I co-founded, and were rewritten here to be generic, with fictional examples (a made-up "Acme Learning") and no company data.

**[→ Explore the interactive map](https://geraldotomaz.github.io/product-skills/map/)**: every skill by category and by phase, and the pipelines that chain them, with each human-approval gate marked ✋.

<p align="center"><img src="docs/assets/bench-summary.png" width="720" alt="Product Skills, experiment 01. Same model, better methodology: accuracy score 56% without product skills, 100% with them (+44 percentage points); 37% fewer output tokens, 17% less response time, 4.4% lower cost per answer. By question, without vs with, 95% intervals: engagement 11 to 47% vs 84 to 100%, activation 39 to 78% vs 84 to 100%, win-back 43 to 82% vs 84 to 100%, paying customers 53 to 89% vs 84 to 100%. No observed regression on two simple questions."></p>

<p align="center"><sub>Pilot: 6 questions × 5 runs per arm, one model, fictional data. <a href="#what-makes-these-different">How it was measured</a> · <a href="docs/assets/bench-growth.png">Full results by task</a></sub></p>

## How skills work

A skill is a folder with a `SKILL.md` file: a method, its checklists and its templates, written for an AI agent. When your request matches what a skill is for, the agent loads it and follows that method instead of improvising. The format is open, so the same folder works in Claude Code, in claude.ai and Claude Desktop, and in Codex, Cursor and other agents that read `SKILL.md`. Claude Code also gets plugins, pipeline commands and an optional routing hook.

## Install

**Claude Code:** pick a plugin by category (Claude Code 2.1.275 or later):

```text
/plugin install growth --marketplace geraldotomaz/product-skills
```

**Codex, Cursor and other agents:** copy one skill with the [`skills` CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add geraldotomaz/product-skills --skill pricing
```

**claude.ai and Claude Desktop:** zip one skill folder (for example `skills/growth/pricing`) and upload it in Claude's settings, under Skills.

Start with one, see if it helps, then add more. Every skill works on its own. Other ways to install are [below](#more-ways-to-install).

## The skills

Grouped by the phase of product work they serve. The plugin column says what to install.

<!-- catalog:start -->
### Discover

| Skill | Use it to | Plugin |
|---|---|---|
| [Market Mining](skills/research/market-mining/) | Map a market's pains, jobs and competitors from thousands of public posts and reviews, with confidence levels. | `research` |
| [UX Research](skills/design/ux-research/) | Plan and synthesize user research that answers the decision you actually need to make. | `design` |

### Decide

| Skill | Use it to | Plugin |
|---|---|---|
| [Product Strategy](skills/product/product-strategy/) | Choose where to play and how to win, then pressure-test the strategy before you commit. | `product` |
| [AI Product Manager](skills/product/ai-product-manager/) | Decide whether an AI feature is worth building and review it before launch. | `product` |
| [Plan an Initiative](skills/product/plan-initiative/) | Take an idea from validation to launch plan, with a go, rework or kill call along the way. | `product` |
| [Product Leadership](skills/product/product-leadership/) | Run a product org: decision rights, outcome roadmaps and OKRs, team design, review cadence. | `product` |
| [Strategic Storytelling](skills/gtm/strategic-storytelling/) | Turn a proposal into a story that leadership, investors or the team will act on. | `gtm` |

### Design

| Skill | Use it to | Plugin |
|---|---|---|
| [UX Design](skills/design/ux-designer/) | Design flows where every screen has its empty, loading, error and success states, including AI interactions. | `design` |
| [UI Design](skills/design/ui-designer/) | Give a screen clear hierarchy, spacing, type and contrast, without the generic AI look. | `design` |
| [Design System](skills/design/design-system/) | Build and govern tokens and components, and review UI changes against them. | `design` |

### Build

| Skill | Use it to | Plugin |
|---|---|---|
| [Backend Engineer (Python)](extras/engineering/backend-engineer/) | Build FastAPI and SQLAlchemy features with safe migrations, typed code and tests that keep LLM calls apart. | `engineering-extras` |
| [Frontend Engineer (Next.js)](extras/engineering/frontend-engineer/) | Build Next.js and React screens with every state covered, including components inside AI chat. | `engineering-extras` |

### Ship

| Skill | Use it to | Plugin |
|---|---|---|
| [LLM Evals](skills/ai/llm-evals/) | Know whether a prompt, model, tool or new skill made your AI feature better or worse before it ships. | `ai` |
| [AI Code Review](skills/review/ai-code-review/) | Review a pull request as a merge gate, with extra checks for LLM features and AI-written code. | `review` |
| [Feature Strategic Review](skills/product/feature-strategic-review/) | Audit a live feature from code to product, growth, pricing and UX, and get one verdict. | `product` |
| [Terms of Use](skills/legal/legal-terms/) | Check or draft Terms of Use against what the code really does and current regulation, for a lawyer to review. | `legal` |
| [E2E Tests (Playwright)](extras/engineering/e2e-runner/) | Write and maintain browser tests at the cheapest layer that catches the bug. | `engineering-extras` |

### Launch

| Skill | Use it to | Plugin |
|---|---|---|
| [Positioning and Messaging](skills/gtm/positioning-and-messaging/) | Decide what a product leads with and turn it into one message, proof and a launch measurement plan. | `gtm` |
| [Marketing Lead](skills/gtm/gtm-marketing-lead/) | Plan campaigns and write on-brand copy for email, ads, landing pages and social. | `gtm` |
| [SEO Strategy](skills/gtm/seo-strategy-planner/) | Size what organic search is worth, plan topic clusters and get cited in AI answers. | `gtm` |

### Grow

| Skill | Use it to | Plugin |
|---|---|---|
| [Growth Model](skills/growth/growth-model/) | Model growth as loops that compound, and project active users cohort by cohort. | `growth` |
| [Retention](skills/growth/retention/) | Find the activation metric that predicts retention, then fix engagement, churn and win-back. | `growth` |
| [Product Analytics](skills/growth/product-analytics/) | Get a number you can trust, explain why a metric moved and read an experiment correctly. | `growth` |
| [Conversion Optimization](skills/growth/conversion-optimization/) | Find what stops visitors from signing up or paying, and rank fixes by evidence. | `growth` |
| [Experimentation](skills/growth/experimentation/) | Decide the rule before an A/B test runs, size it, and know when the result means ship. | `growth` |
| [Monetization Strategy](skills/growth/monetization-strategy/) | Choose what you charge for, how you package it and where payment enters the journey. | `growth` |
| [Pricing](skills/growth/pricing/) | Set or change prices, tiers and discounts, and model the revenue effect before you do. | `growth` |
| [SaaS Metrics and BizOps](skills/growth/saas-metrics-and-bizops/) | Build MRR bridges, unit economics and investor metrics with consistent definitions. | `growth` |
<!-- catalog:end -->

## Using the skills

Claude Code picks a skill up when your request matches its description. For example:
- "what should we charge for the Pro plan?" uses Pricing;
- "review this PR before merge" uses AI Code Review;
- "is our Copilot getting better?" uses LLM Evals.

Claude Code also has built-in `/code-review` and `/security-review` commands. Use AI Code Review when the change touches LLM features, prompts, tools or agent-written code: it traces what the model can see and what it can cause.

Broad questions ("how engaged are our users?") often get answered without any skill. When you want the skill's method applied every time, name it: "use the retention skill to …", or `/growth:retention …` in Claude Code. Our tests found that a skill changes the method the agent uses, not the accuracy of its arithmetic, and only when it is invoked (see `evals/premise/`).

**Make it automatic.** Install the `pipelines` plugin. Its `product-router` skill picks the right skill for a plain request, and a session-start hook adds a short block ([`ROUTING.md`](ROUTING.md)) that sends product work to the router and keeps the conventions that matter most (denominators, Day N, sources, approval gates) in context, again after `/clear` or compaction. Turn it off with `PRODUCT_SKILLS_ROUTING=off`. With other agents, paste the block into your `CLAUDE.md` or `AGENTS.md`. In a small pilot with the hook on, a broad question ("how engaged are our learners?") went router → `retention` and got the engagement tiers right in 3 of 3 runs; with the router alone, a skill was called in 1 of 3 (`evals/premise/RESULTS-router.md`).

## What makes these different

- **Built for AI products:** evals with calibrated LLM judges (`llm-evals`), Generative UI and chat-surface rules (`frontend-engineer`), guardrails for tool-using agents (`ai-code-review`), cost to serve in pricing (`pricing`).
- **Tested, and you can test your own.** The chart above comes from two evals. An input eval asks whether a plain question, with no skill named, loads the right skill (20 of 20 did). An output eval runs the same model with and without the skills, five times per question, and grades the answers blind against an answer key, with control questions that need no method to check the skills do not get in the way. The method is written up in `llm-evals` ([evaluating an agent skill](skills/ai/llm-evals/references/evaluating-skills.md)), with a route from draft to shipped skill, so you can run the same check on a skill you write.
- **Evidence over opinion.** Numbers carry their source, assumptions are labelled, and confidence levels are explicit.
- **Humans stay in charge.** Anything that publishes, sends, spends, deploys or changes prices stops for explicit approval.
- **One owner per concept.** Skills link to each other instead of repeating each other: pricing ↔ monetization, retention ↔ growth model, analytics ↔ conversion.

## Pipelines

Each pipeline in [`map/pipelines.json`](map/pipelines.json) is also a Claude Code command. Install the `pipelines` plugin plus the plugins whose skills the pipeline uses:

```text
/plugin install pipelines --marketplace geraldotomaz/product-skills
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

## More ways to install

**Claude Code plugins.** One plugin per category; install the ones you need:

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

`engineering-extras` holds stack-specific skills (Python/FastAPI, Next.js, Playwright); install it only if that is your stack. On Claude Code versions before 2.1.275, add the marketplace first, then install by name:

```text
/plugin marketplace add geraldotomaz/product-skills
/plugin install growth@product-skills
```

**Codex, Cursor and other agents** ([`skills` CLI](https://github.com/vercel-labs/skills)):

```bash
npx skills add geraldotomaz/product-skills --skill pricing --skill retention -a codex
```

**claude.ai and Claude Desktop:** zip one skill folder and upload it in Claude's settings, under Skills.

```bash
git clone https://github.com/geraldotomaz/product-skills.git
cd product-skills/skills/growth && zip -r pricing.zip pricing
```

**Copy by hand:** put a skill folder in your project's `.claude/skills/`.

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
