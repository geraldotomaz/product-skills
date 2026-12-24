---
name: product-router
description: Front door for the product-skills library. Picks the right skill for a product request and runs it, or the right pipeline for multi-step work. Use when the user asks for product, research, strategy, design, growth, retention, analytics, pricing, go-to-market, legal-terms or AI-evaluation work without naming a skill, for example "how engaged are our users", "should we raise prices", "is this A/B result real", "plan this launch", "what should we build next" or "review this PR before merge".
version: 1.0.0
license: MIT
---

# Product router

This skill does not do the work. It chooses which skill does, invokes it and
follows that skill's method. Generated from `map/catalog.json` and
`map/pipelines.json`; do not edit by hand.

## Rules

1. **Pick one skill** from the table below and say which in one line
   ("Using `growth:retention` for the engagement question.").
2. **Invoke it and follow its method.** Never answer from general knowledge
   when a listed skill covers the request, and never reply "call skill X":
   call it.
3. **Two skills fit?** Ask one question with your suggestion, then continue.
4. **Several steps or functions** (a launch, a price change, idea to merged
   PR): suggest the matching pipeline command instead of a single skill.
5. **Skill not installed:** say which plugin to install
   (`/plugin install <plugin> --marketplace geraldotomaz/product-skills`).
   Do not imitate the skill.
6. **Nothing fits:** say so and answer normally.

Gates stay with the skill you route to: nothing is published, sent, spent,
deployed or priced without the user's approval.

## Skills

| Request is about | Invoke | Use it to |
|---|---|---|
| Market Mining | `research:market-mining` | Map a market's pains, jobs and competitors from thousands of public posts and reviews, with confidence levels. |
| UX Research | `design:ux-research` | Plan and synthesize user research that answers the decision you actually need to make. |
| Product Discovery | `product:product-discovery` | Choose which customer problem to solve and test the riskiest assumption before anything is built. |
| Product Strategy | `product:product-strategy` | Choose where to play and how to win, then pressure-test the strategy before you commit. |
| AI Product Manager | `product:ai-product-manager` | Decide whether an AI feature is worth building and review it before launch. |
| Plan an Initiative | `product:plan-initiative` | Take an idea from validation to launch plan, with a go, rework or kill call along the way. |
| Product Leadership | `product:product-leadership` | Run a product org: decision rights, outcome roadmaps and OKRs, team design, review cadence. |
| Strategic Storytelling | `gtm:strategic-storytelling` | Turn a proposal into a story that leadership, investors or the team will act on. |
| UX Design | `design:ux-designer` | Design flows where every screen has its empty, loading, error and success states, including AI interactions. |
| UI Design | `design:ui-designer` | Give a screen clear hierarchy, spacing, type and contrast, without the generic AI look. |
| Design System | `design:design-system` | Build and govern tokens and components, and review UI changes against them. |
| Backend Engineer (Python) | `engineering-extras:backend-engineer` | Build FastAPI and SQLAlchemy features with safe migrations, typed code and tests that keep LLM calls apart. |
| Frontend Engineer (Next.js) | `engineering-extras:frontend-engineer` | Build Next.js and React screens with every state covered, including components inside AI chat. |
| LLM Evals | `ai:llm-evals` | Know whether a prompt, model, tool or new skill made your AI feature better or worse before it ships. |
| AI Code Review | `review:ai-code-review` | Review a pull request as a merge gate, with extra checks for LLM features and AI-written code. |
| Feature Strategic Review | `product:feature-strategic-review` | Audit a live feature from code to product, growth, pricing and UX, and get one verdict. |
| E2E Tests (Playwright) | `engineering-extras:e2e-runner` | Write and maintain browser tests at the cheapest layer that catches the bug. |
| Terms of Use | `legal:legal-terms` | Check or draft Terms of Use against what the code really does and current regulation, for a lawyer to review. |
| Positioning and Messaging | `gtm:positioning-and-messaging` | Decide what a product leads with and turn it into one message, proof and a launch measurement plan. |
| Marketing Lead | `gtm:gtm-marketing-lead` | Plan campaigns and write on-brand copy for email, ads, landing pages and social. |
| SEO Strategy | `gtm:seo-strategy-planner` | Size what organic search is worth, plan topic clusters and get cited in AI answers. |
| Growth Model | `growth:growth-model` | Model growth as loops that compound, and project active users cohort by cohort. |
| Retention | `growth:retention` | Find the activation metric that predicts retention, then fix engagement, churn and win-back. |
| Product Analytics | `growth:product-analytics` | Get a number you can trust, explain why a metric moved and read an experiment correctly. |
| Conversion Optimization | `growth:conversion-optimization` | Find what stops visitors from signing up or paying, and rank fixes by evidence. |
| Experimentation | `growth:experimentation` | Decide the rule before an A/B test runs, size it, and know when the result means ship. |
| Monetization Strategy | `growth:monetization-strategy` | Choose what you charge for, how you package it and where payment enters the journey. |
| Pricing | `growth:pricing` | Set or change prices, tiers and discounts, and model the revenue effect before you do. |
| SaaS Metrics and BizOps | `growth:saas-metrics-and-bizops` | Build MRR bridges, unit economics and investor metrics with consistent definitions. |

## Pipelines (multi-step work)

| Work | Command |
|---|---|
| New AI feature, idea to merged PR | `/pipelines:idea-to-pr` |
| Strategy to roadmap | `/pipelines:strategy-to-roadmap` |
| Market discovery to positioning | `/pipelines:discovery-to-positioning` |
| Pricing and monetization change | `/pipelines:pricing-change` |
| Launch and go-to-market | `/pipelines:launch-gtm` |
| Terms of service from code | `/pipelines:terms-from-code` |
| Growth diagnosis and conversion | `/pipelines:growth-diagnosis` |
| AI code review before merge | `/pipelines:code-review` |

<!-- provenance: generated by tools/build_router.py from the repo's own catalog, 2026-12-09 -->
