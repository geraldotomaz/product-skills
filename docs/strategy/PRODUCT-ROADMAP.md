# Product roadmap

Status: **proposal for approval, revision 2** (after an independent review). Nothing below has been built.

## What changed in revision 2

- **Test the premise before building.** In Claude Code an agent can already run Python, so it may compute numbers correctly without our package. The real failure may be *definitions* (NRR vs GRR, payback on revenue vs gross margin), which a definitions document fixes without code. A cheap test comes first; `product-calc` is built only if the test shows a gap.
- **Answer keys are independent.** Benchmark answers come from hand-worked spreadsheets, never from `product-calc`, so the tool under test is not its own grader.
- **Provenance before promotion.** Three skills adapted from DuoAI team work: permission granted by DuoAI (2026-12-01).
- **Default install is product-only.** Engineering skills (`backend-engineer`, `frontend-engineer`, `e2e-runner`) move to `extras/` so a global install does not take over users' coding work.
- **claude.ai and Claude Desktop are a first-class channel**, because that is where many product leaders use Claude.
- **Scope cut for one part-time maintainer.** Registry rewrite, metadata migration, pipeline YAML, map configurator, ledger, `metrics` and `experiments` are all deferred behind gates.
- One set of stage names is used across all documents (below).

## Stages

| Stage | Duration (part-time) | Outcome | Gate to continue |
|---|---|---|---|
| **S0. Hygiene + premise test** | 2 weeks | Safe to install; first evidence on whether skills/tools help | See "S0 gate" |
| **S1. Definitions + one honest benchmark** | 3–5 weeks | `DEFINITIONS.md`; one skill benchmarked with CI and regressions; examples in README | People use it: see "S1 gate" |
| **S2. Computation (conditional)** | 4–6 weeks | `product-calc` for the area(s) where S0 found errors: economics and/or growth metrics (library + CLI; MCP if Desktop users ask) | Only if S0 showed numeric errors the skill alone did not fix, decided separately for economics and growth |
| **S3. Workflows and map (conditional)** | 4–6 weeks | Pipeline YAML, generated pipeline skills, map goal picker + command builder | Only if users ask for pipelines |
| **S4. Later (conditional)** | — | `experiments`, eval statistics as a package, `metrics`, product ledger | Only on demand |

### S0. Hygiene + premise test (2 weeks)

1. **Provenance:** done. DuoAI granted permission for `backend-engineer`, `frontend-engineer`, `e2e-runner` on 2026-12-01; recorded in `CREDITS.md`.
2. **Install safety:** move engineering skills to `extras/`; README shows "try one skill" first, then a category, never "copy everything globally".
3. **Distribution with existing tools:** `.claude-plugin/marketplace.json` (one plugin per category); `npx skills add` instructions; zip download + upload steps for claude.ai/Desktop.
4. **Validator** (~100 lines) added to `build_map.py` flow + one GitHub Action. Keep `map/pipelines.json` and frontmatter as they are.
5. **Premise test** (owner approves spend; estimate ~$20–50, to be confirmed before running):
   - 12 tasks, **answers worked out by hand in a spreadsheet**:
     - 6 economics tasks on a fictional subscriptions CSV (MRR bridge, NRR vs GRR, CAC payback on gross margin, LTV, price-change break-even, AI cost-to-serve per plan) against `saas-metrics-and-bizops` / `pricing`;
     - 6 growth tasks on a fictional events CSV (N-day vs unbounded retention by cohort, whether the curve flattens, activation-metric validation, user states and growth accounting with quick ratio, windowed funnel conversion, engagement frequency such as L7/L28) against `retention` / `growth-model` / `product-analytics`.
   - Arms: no skill vs the matching current skill. 3 trials each, in Claude Code with normal tools (Python available in both arms). Estimate ~$30–70, confirmed before running.
   - Event-level growth data is where agents are most likely to err even with Python (cohort assignment, time windows, which users count as active), so the two halves may give different answers: decide per area.
   - Read every transcript. Record: wrong numbers, wrong definitions, missing assumptions.
6. **Five conversations** with product leaders who use Claude (any surface). Question: would you use this, where, for which decision?

**S0 gate:**
- Baseline already gets numbers right → `product-calc` is dropped as the lead bet; S1 focuses on definitions and evidence.
- Baseline makes numeric errors the skill does not fix → S2 is justified.
- Fewer than 3 of 5 leaders would use it → re-target the primary user (likely technical founders and growth analysts) before S1.

**S0 gate result (2026-12-02).** Evidence in `evals/premise/RESULTS-run1.md` to `RESULTS-run4.md` (Sonnet, about 150 runs, $20.85):
- With definitions written in the prompt, the model computes every economics and growth metric correctly without skills (36/36 growth, 34/36 economics without the plugin). With vague questions it chooses sensible definitions and avoids the planted data traps on its own.
- Skills did not improve accuracy. They changed **method**: with the activation method in the `retention` skill, every run used the same stated selection rule (threshold sweep, phi, risk ratio with CI); without it, each run eyeballed a different threshold. With the SaaS conventions, the paying-customer count and LTV were consistent (3/3 vs 1/3).
- Content and triggering are separate results. With explicit invocation, the engagement method appeared in 3/3 runs with the skill and 0/3 without; the projection method was consistent 3/3 vs 2/3 (`RESULTS-run5.md`). Automatic invocation depends on the model and on how the user asks: specific questions fire skills, broad ones usually do not. Method rules must live in the SKILL.md body; references are rarely opened.

**Decision:** `product-calc` (S2) is dropped; accuracy is not the problem. S1 changes focus from "definitions + accuracy benchmark" to **methods + triggering**: port each method's decision rule into the skill body, rewrite descriptions with the nouns users actually say, test each change with a small with/without run that scores method use under explicit invocation (content) and, separately, automatic invocation (triggering) (cost ≈ $1–3 per batch), and recommend explicit invocation in the README. The benchmark in S1 measures method consistency, not arithmetic.

### S1. Definitions + one honest benchmark (3–5 weeks)

- `docs/DEFINITIONS.md`: every SaaS, AI-economics **and growth** metric (retention variants, activation, user states, growth accounting, quick ratio, funnels, engagement frequency) with formula, variants and common mistakes. Useful alone, citable, no code.
- Skills reference it.
- Close the method gaps listed in `docs/strategy/SKILL-METHOD-GAPS.md`, starting with the skills covered by the premise test, in `references/` files.
- Benchmark **one** skill properly: 20–30 tasks, 5 trials, two arms (no skill / skill), hand-worked answer keys, deterministic checks, calibrated judge where needed, paired CI, regressions listed. One stats script `evals/stats.py` (stdlib).
- README: before/after example transcript, a 60-second quickstart.
- Launch post and listings (owner posts and submits).

**S1 gate:** at least one of: ≥3 external users reporting use, ≥2 external issues/PRs from the target segment, or measurable install growth over 4 weeks. Otherwise stop adding features and improve the skills that have evidence.

### S2–S4

As in `docs/architecture/MODULE-ASSESSMENT.md`, each only when its gate is met. If `product-calc` is built, the stats script moves into it as `product_calc.evalstats`.

## Prioritization (revised; "portfolio" column removed)

Scores 1–5 (5 = best). Effort and maintenance: 5 = cheapest.

| Item | User value | Differentiation | Feasibility | Effort | Maintenance | Adoption | Total |
|---|---|---|---|---|---|---|---|
| Provenance fix + extras split | 4 | 1 | 5 | 5 | 5 | 4 | 24 |
| Marketplace + install docs (incl. claude.ai) | 4 | 1 | 5 | 5 | 5 | 5 | 25 |
| Premise test | 4 | 3 | 5 | 4 | 5 | 2 | 23 |
| DEFINITIONS.md | 4 | 3 | 5 | 4 | 4 | 3 | 23 |
| One-skill benchmark | 4 | 4 | 3 | 3 | 3 | 3 | 20 |
| Validator + CI | 2 | 1 | 5 | 5 | 5 | 2 | 20 |
| `product-calc` economics | 3* | 3 | 4 | 2 | 3 | 3 | 18 |
| Pipelines + map builder | 3 | 3 | 4 | 3 | 3 | 3 | 19 |
| `experiments` | 3 | 2 | 4 | 3 | 4 | 2 | 18 |
| Ledger | 3 | 3 | 3 | 3 | 3 | 2 | 17 |
| Installer CLI | 1 | 1 | 4 | 2 | 2 | 1 | 11 |
| Vendor analytics MCPs | 1 | 1 | 3 | 2 | 1 | 1 | 9 |

\* Depends on the premise test.

## 7 / 30 / 90 days (one part-time maintainer)

**7 days:** provenance decision; extras split; marketplace + install docs incl. claude.ai; premise test run and read; first 2–3 leader conversations.

**30 days:** S0 gate decided; `DEFINITIONS.md`; validator + CI; example transcripts in README; benchmark tasks and answer keys written; launch post.

**90 days:** one published benchmark with CI and regressions; either `product-calc` 0.1 (if S0 justified it) or a second benchmarked skill; decision on S3 based on user requests.

## Adoption strategy

- Show the output: before/after transcripts and a real worked NRR/payback answer in the README.
- Channels with dates set by the owner: launch post, Claude plugin directory, skills.sh, communities where product leaders discuss AI tools.
- Discussions on; "good first issue" items (new eval tasks with hand-worked answers, definitions).
- Avoid: star campaigns, skill-count marketing, telemetry.

## Success metrics (no telemetry)

| Metric | Source | Note |
|---|---|---|
| Installs | GitHub clones/referrers (owner), plugin and `npx skills` usage where reported | skills.sh numbers used only as a rough signal: their definition is unpublished |
| Downloads | PyPI (only if S2 happens) | — |
| External issues and PRs from the target segment | GitHub labels | Main signal |
| Users reporting a decision made with it | Conversations | ≥3 by day 90 |
| Evidence | Benchmark reports | ≥1 skill with Δ, CI and regressions by day 90 |

## Maintenance cost (estimated)

- Agent Skills spec and plugin-eval format changes: ~1–2 h/month.
- Re-running the benchmark on model changes: a few hours plus model spend, 2–4×/year.
- Issue triage: unknown until there are users; budget 1–2 h/week.

## Final recommendation (revised)

1. **Primary user:** product leaders who use Claude for analysis and planning, in a coding agent *or* claude.ai/Desktop. To be confirmed by five conversations; fallback segment is technical founders and growth analysts.
2. **Problem:** product analysis from agents uses inconsistent definitions and unproven instructions.
3. **Differentiation:** published with/without evidence on product tasks (including regressions) and rigorous metric definitions. Output-eval CI exists elsewhere (product-on-purpose) and AI cost tooling exists (e.g. LiteLLM, tokencost, Langfuse), so the claim is "first to publish product-task uplift with confidence intervals", not "nobody does evals".
4. **Do not build:** installer CLI, workflow engine, eval runner, vendor analytics connectors, market-intelligence code, generative-UI kit, awesome list, graph database, multiple repositories.
5. **First executable component:** the premise test harness and `evals/stats.py`. `product-calc` economics only if the test justifies it.
6. **MVP:** safe, easy install on all surfaces + `DEFINITIONS.md` + one skill with a published, honest benchmark + example outputs.
7. **7 / 30 / 90 days:** above.
8. **Single repository:** yes.
9. **Measuring value:** external issues/PRs from the target segment, users naming a decision it helped, install signals; no telemetry.
10. **Proving skills help:** paired with/without benchmark, hand-worked answer keys, deterministic checks first, calibrated judge, CIs, regressions published.
