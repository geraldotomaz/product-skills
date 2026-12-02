# Pipeline schema

## What a pipeline is

A named, ordered set of skills that produces specific artifacts, with explicit human approval points. It is **content**, not a runtime: any agent can follow it, and Claude Code can optionally run gated stages as workflows.

## Schema (`pipelines/<name>.yaml`)

```yaml
schema: 1
name: pricing-change
title: Pricing and monetization change
goal: Change prices with a defensible revenue model and a safe rollout.
goals: [optimize-pricing]               # links to map goals
inputs:
  - id: price_list
    description: Current plans, prices and limits
    required: true
  - id: subscriptions
    description: Subscriptions export (CSV) for the last 12 months
    required: false
budget:
  max_cost_usd: 5            # advisory; enforced where the runtime supports it
  max_minutes: 60
steps:
  - id: model
    skill: monetization-strategy
    output: artifacts/monetization-model.md
  - id: numbers
    skill: saas-metrics-and-bizops
    uses: [subscriptions]
    tools: [product-calc:econ]
    output: artifacts/baseline-metrics.json
    validate:
      - type: json_schema
        schema: product-calc/econ-result
  - id: price
    skill: pricing
    depends_on: [model, numbers]
    output: artifacts/pricing-recommendation.md
    validate:
      - type: sections
        required: [Price points, Fences, Revenue impact, Risks, Rollout]
  - id: approve-price
    gate: Human approves the new prices and the rollout plan before anything changes
    depends_on: [price]
  - id: terms
    skill: legal-terms
    depends_on: [approve-price]
    output: artifacts/terms-changes.md
  - id: story
    skill: strategic-storytelling
    depends_on: [approve-price]
    output: artifacts/customer-announcement.md
on_failure: stop            # stop | skip_step | ask
ledger: optional             # emit decision/experiment records if the user has a product/ folder
```

Rules:
- A step has either `skill` or `gate`.
- `depends_on` defaults to the previous step; steps with no dependency between them may run in parallel.
- Outputs are files in the user's working directory, never sent anywhere.
- Any step whose skill can publish, send, spend, deploy or change prices must be followed by a `gate`. The validator enforces this using a list of "consequential" skills.

## How it runs

| Runtime | Mechanism | Gates |
|---|---|---|
| Any agent (Claude Code, Codex, Cursor...) | Generated **pipeline skill** `skills/pipelines/<name>/SKILL.md`: steps, inputs, outputs, validation, "STOP and ask the user" at each gate | The agent stops and asks; relies on agent compliance |
| Claude Code, stronger guarantee | One saved workflow per stage between gates; the user starts the next stage after approving | Enforced by the stage boundary |
| Scripted (CI, batch) | Claude Agent SDK script with `canUseTool` approval callback | Enforced in code |

We ship the first two. The third is an example in `examples/`, not a supported product.

## Why no engine

- Gates are the hard part, and stage boundaries already enforce them.
- State is the artifacts on disk; rerunning a stage reads them.
- Observability: the runtimes log transcripts; budgets are runtime settings.
- Building a scheduler, retry logic and state store would duplicate LangGraph or the Agent SDK for a use case that runs a handful of steps.

Revisit only if users need unattended, multi-hour pipelines with retries, and then build on the Agent SDK or LangGraph rather than from scratch.
