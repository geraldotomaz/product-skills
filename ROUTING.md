# Make routing automatic

Skills are chosen by their descriptions, and broad questions ("how engaged are our users?") often get answered without one. Text in your project's `CLAUDE.md` (or `AGENTS.md`) is loaded on every turn, so a short note there sends product work through the router and keeps the conventions that matter most in front of the agent.

**In Claude Code you do not need to paste anything.** The `pipelines` plugin (which holds `product-router`) adds this block to the context at the start of every session and again after `/clear` or a compaction, through a `SessionStart` hook that only prints this text (`pipelines/hooks/hooks.json`). To turn it off, set `PRODUCT_SKILLS_ROUTING=off` in your environment.

Paste the block yourself into your project's `CLAUDE.md` (or `AGENTS.md`) when you use another agent, do not install the `pipelines` plugin, or turned the hook off:

```markdown
## Product work (product-skills)

- For product, research, design, growth, analytics, pricing, go-to-market or AI-eval work,
  invoke the matching skill before answering (plugin:skill). Use `pipelines:product-router`
  only when unsure which one fits. Multi-step work: the matching `/pipelines:<command>`.
  ai: llm-evals
  design: design-system, ui-designer, ux-designer, ux-research
  growth: conversion-optimization, experimentation, growth-model, monetization-strategy, pricing, product-analytics, retention, saas-metrics-and-bizops
  gtm: gtm-marketing-lead, positioning-and-messaging, seo-strategy-planner, strategic-storytelling
  legal: legal-terms
  product: ai-product-manager, feature-strategic-review, plan-initiative, product-discovery, product-leadership, product-strategy
  research: market-mining
  review: ai-code-review
  engineering-extras: backend-engineer, e2e-runner, frontend-engineer

Conventions that always apply:
- Every rate states numerator, denominator and window. Tier or segment shares use the users
  active in the window as the denominator; report inactive users as a separate line.
- Day N retention says whether it is N-day or unbounded, calendar day or 24 hours, and
  excludes cohorts too young to have reached day N.
- Every number carries its source or is labelled as an assumption; mark gaps [NEEDS EVIDENCE].
- Prioritize with impact × confidence ÷ effort, each 1–5.
- Answers lead with the result, then one table and at most three caveats.
- Stop for human approval before anything is published, sent, spent, deployed, or a price changes.
```

**What this changes, and what it does not.** The note helps the right skill get *invoked*; it does not change what a skill does once invoked. The conventions in the block are content too, always loaded, so if you measure the effect, compare four arms: no plugin, plugin only, plugin plus this note, and explicit invocation by name (see `docs/evals/BENCHMARK-METHODOLOGY.md` §9). Untested so far.
