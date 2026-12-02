# Product vision

## One line

**Product skills that prove they work, and product math that is computed, not guessed, for teams building AI products.**

The broader framing "an open-source agentic toolkit for building, launching and growing AI-native products" is the direction. It is too wide to be the promise on day one; the line above is what we can actually deliver and defend.

## Problem

Coding agents are now where many product leaders do analysis and planning. Today they:

1. **Use inconsistent definitions, and sometimes guess numbers.** NRR vs GRR, payback on revenue vs gross margin, which churn. *Hypothesis to test in S0:* in a coding agent the model can run Python, so arithmetic may be fine and definitions may be the real problem.
2. **Run on unproven instructions.** Hundreds of PM skills exist; almost none show evidence that they improve output, and published research on coding skills shows uplift is uneven and sometimes negative.
3. **Skip checkpoints.** Multi-step product workflows (pricing change, launch) have steps that must not happen without a human.

## What we deliver

| Layer | What | Build or reuse |
|---|---|---|
| Knowledge | ~27 focused skills, leadership and AI-product depth | Exists; trim and test |
| Evidence | Public with/without benchmarks on product tasks, with confidence intervals and regressions | Build cases + stats; reuse `claude plugin eval`, promptfoo |
| Definitions | `DEFINITIONS.md`: every metric with formula, variants, common mistakes | Build (S1) |
| Computation | `product-calc` economics; library + CLI (+ MCP for Desktop if asked) | Build only if S0 shows a numeric gap (S2) |
| Workflows | Pipelines with declared inputs, outputs and approval gates, runnable by any agent | Build format + validator; reuse agent runtimes |
| Experience | Map that turns a goal into an install command and a pipeline | Extend existing map |
| Distribution | Plugin marketplace + `npx skills add` + zip upload for claude.ai/Desktop | Reuse |

## Principles

1. **Integrate before building.** Installers, eval runners, workflow engines and analytics connectors already exist.
2. **Code computes, models reason.** Any number a decision depends on comes from tested code with its formula and assumptions attached.
3. **Evidence or it does not ship.** A skill without cases is "experimental"; a claim of improvement needs a report.
4. **Humans approve consequences.** Publishing, sending, spending, pricing and deploying always stop for approval.
5. **Small and composable.** Each part is useful alone: a skill without the package, the package without the skills, the benchmark method without either.
6. **No invasive telemetry.** Measure adoption through public signals only.

## Non-goals

- A general skills installer or CLI.
- A workflow engine, an eval runner, or an analytics platform.
- Being the largest PM skill catalogue.
- A hosted service that holds users' API keys or data.
