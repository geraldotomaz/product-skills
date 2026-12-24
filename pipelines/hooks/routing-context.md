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
