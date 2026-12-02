# Module assessment: 17 proposed domains + knowledge graph

Question: which product-lifecycle domains deserve **executable software**, and which are better served by skills, integrations or a feature inside another module?

Stages (S0–S4) follow `docs/strategy/PRODUCT-ROADMAP.md`. Every "build" below is conditional on that roadmap's gates, starting with the S0 premise test.

Rule used: a domain gets code only if (a) the output is a number or a structure that can be wrong in a checkable way, (b) no mature open-source or vendor tool already gives it to an agent, and (c) at least one existing skill would call it.

## Summary

| # | Domain | Decision | Lives in |
|---|---|---|---|
| 1 | Market Intelligence | **Keep as skill** (scripts exist) | `market-mining` |
| 2 | Customer Intelligence | **Merge** with 1 as evidence records | `market-mining`, `ux-research`, ledger `evidence` |
| 3 | Opportunity Discovery | **Merge** into Decision Intelligence (scoring) | `product-calc.decisions` (later) |
| 4 | Product Strategy | **Skill only** | `product-strategy` |
| 5 | Product Analytics | **Definitions first; code only if S0 growth tasks justify (S2)**; integrate vendor MCPs | `product-calc.metrics` |
| 6 | Experimentation Engine | **Build** (thin, agent-facing) | `product-calc.experiments` |
| 7 | Business Economics | **Definitions first; code only if S0 justifies (S2)** | `product-calc.economics` |
| 8 | Pricing & Monetization | **Merge** into 7 | `product-calc.economics.pricing` |
| 9 | Growth Intelligence | **Merge**: growth accounting into 7, rest skill | `product-calc.economics`, `growth-model` |
| 10 | Product Design | **Skill only**, integrate a11y tools | design skills |
| 11 | Product Delivery | **Discard** as module; skills + existing tracker MCPs | engineering skills |
| 12 | AI Engineering | **Merge** into 13 and 7 | `llm-evals`, `economics.ai_cost` |
| 13 | AI Product Evals | **Build small** (`evals/stats.py` in S1); integrate runners | `evals/` + `product-calc.evalstats` |
| 14 | Go-to-Market | **Skill only**; launch as a pipeline | gtm skills, `launch` pipeline |
| 15 | Decision Intelligence | **Build later** (decision records + scoring) | ledger + `product-calc.decisions` |
| 16 | Portfolio Management | **Merge** into 15; skill first | new `portfolio-review` skill |
| 17 | Product Leadership | **Skill only** | `product-leadership` |
| — | Product Knowledge Graph | **Defer; start as a file convention ("product ledger")**, not a database | `ledger/` schema + validator |

Result: **at most one Python package (`product-calc`, working name), built only if the premise test justifies it**, plus an evals folder and later a ledger schema. Not 17 packages and not 6 repositories.

---

## Per-module detail

Format: **Skills** mapped · **Needs code?** · **Deterministic vs LLM** · **Interfaces** · **Alternatives** · **Differentiation** · **Depends on** · **Cost** (build / maintain) · **Value metric** · **Decision**.

### 1. Market Intelligence
- **Skills:** `market-mining` (Reddit, app reviews, YouTube scripts), `positioning-and-messaging`, `product-strategy` (competitor map).
- **Needs code?** Collection: yes, already exists. Analysis: no.
- **Deterministic:** fetching, dedupe, mention counts, date filters, TAM/SAM/SOM arithmetic. **LLM:** theme coding, pain synthesis, interpretation.
- **Interfaces:** existing scripts; TAM math goes to `economics.market_size()`.
- **Alternatives:** built-in web search/fetch, many scraping MCPs, Similarweb/Crunchbase (paid).
- **Differentiation:** low. Only the evidence labelling (fact / extracted / estimate / interpretation) is distinctive, and that is a skill rule.
- **Depends on:** ledger `evidence` records (later).
- **Cost:** none new / scrapers break when sites change (medium).
- **Value metric:** share of synthesized claims linked to a source quote.
- **Decision:** keep as skill; no new package.

### 2. Customer Intelligence
- **Skills:** `ux-research`, `market-mining`, `retention` (exit surveys), `product-analytics`.
- **Needs code?** Only for traceability: each insight links to its evidence.
- **Deterministic:** counting tagged quotes per theme, coverage by segment, linking IDs. **LLM:** tagging, clustering, summarizing.
- **Interfaces:** ledger `evidence` and `insight` record types; validator checks every insight cites evidence.
- **Alternatives:** Dovetail, Enterpret, Productboard (closed, paid).
- **Differentiation:** open, file-based, agent-native evidence trail.
- **Depends on:** ledger.
- **Cost:** low once the ledger exists.
- **Value metric:** % of decisions citing customer evidence.
- **Decision:** merge with 1 into "evidence" records; no package.

### 3. Opportunity Discovery
- **Skills:** `product-strategy`, `feature-strategic-review`, `plan-initiative`, `ai-product-manager`.
- **Needs code?** Scoring and ranking only.
- **Deterministic:** RICE/ICE-style scores, expected value, sensitivity of rank to inputs. **LLM:** generating and framing opportunities, estimating inputs (labelled).
- **Interfaces:** `decisions.score(opportunities, method=...)`, `decisions.rank_sensitivity(...)`.
- **Alternatives:** spreadsheets; Productboard.
- **Differentiation:** sensitivity analysis showing when the ranking flips.
- **Depends on:** 15.
- **Cost:** low / low.
- **Value metric:** number of ranks that change under input uncertainty, shown to the user.
- **Decision:** merge into 15.

### 4. Product Strategy
- **Skills:** `product-strategy`, `product-leadership`.
- **Needs code?** No. Diagnosis, choices and trade-offs are reasoning.
- **Alternatives:** many skills and books; our edge is quality and leadership depth.
- **Value metric:** benchmark: rubric pass rate with vs without the skill.
- **Decision:** skill only; benchmark it.

### 5. Product Analytics
- **Skills:** `product-analytics`, `retention`, `growth-model`, `conversion-optimization`.
- **Needs code?** Yes, for **definitions**: activation rate, windowed funnels, N-day vs unbounded retention, user-state model, churn.
- **Deterministic:** all of the above over an event table. **LLM:** choosing the question, interpreting results, writing SQL for a specific warehouse.
- **Interfaces:** `metrics.funnel(events, steps, window)`, `metrics.retention(events, kind="n_day")`, `metrics.user_states(...)`; CLI `product-calc metrics funnel events.csv ...`; MCP tools of the same names over local CSV/DuckDB only.
- **Alternatives:** **official Amplitude, Mixpanel and PostHog MCPs** (PostHog has funnels, retention, lifecycle, SQL); generic Postgres MCPs; Retentioneering for path analysis.
- **Differentiation:** explicit, documented definitions that return their formula; works on a CSV export with no vendor.
- **Depends on:** none.
- **Cost:** medium / medium (edge cases in time windows).
- **Value metric:** agreement with reference results on fixtures; calls of the MCP tools.
- **Decision:** same rule as Business Economics: definitions in `DEFINITIONS.md` first (S1); `product_calc.metrics` in S2 **only if** the S0 growth tasks show agents computing retention, activation or funnels wrongly even with the skill. **Do not** build vendor connectors.

### 6. Experimentation Engine
- **Skills:** `conversion-optimization`, `product-analytics`, `pricing` (price tests), `growth-model`.
- **Needs code?** Yes. LLMs get power and peeking wrong.
- **Deterministic:** sample size, power, MDE, two-proportion and t tests, CIs, Bayesian P(B>A), SRM check, sequential/peeking correction, decision rules. **LLM:** hypothesis framing, choosing metrics and guardrails, explaining results.
- **Interfaces:** `experiments.sample_size(baseline, mde, ...)`, `experiments.analyze(counts, ...)`, `experiments.srm(...)`; CLI `product-calc ab plan|analyze|srm`; MCP `plan_experiment`, `analyze_experiment`, `check_srm`. Every result returns `value`, `formula`, `assumptions`, `warnings`.
- **Alternatives:** GrowthBook gbstats, Spotify Confidence, statsmodels, SciPy (engines without agent interfaces); GrowthBook/PostHog experiment tools only on their own data.
- **Differentiation:** plain inputs, guardrails, explanations attached; tests cross-checked against statsmodels and gbstats.
- **Depends on:** none (uses SciPy/statsmodels).
- **Cost:** medium / low (math is stable).
- **Value metric:** reference-test agreement; benchmark uplift on experiment tasks.
- **Decision:** build in S4, on demand.

### 7. Business Economics
- **Skills:** `saas-metrics-and-bizops`, `growth-model`, `monetization-strategy`, `pricing`, `ai-product-manager`.
- **Needs code?** Yes. Clearest gap found.
- **Deterministic:** MRR/ARR bridge, ARPU, GRR, NRR, logo vs revenue churn, CAC, CAC payback on gross margin, LTV variants, contribution margin, Rule of 40, simple cohort forecasts, P&L scenarios, **AI cost-to-serve** (tokens × price × usage distribution → gross margin per plan). **LLM:** which metric to use, narrative, recommendations.
- **Interfaces:** `economics.mrr_bridge(subscriptions)`, `economics.nrr(...)`, `economics.payback(...)`, `economics.ltv(..., method=...)`, `economics.ai_cost_to_serve(usage, prices)`, `economics.scenario(...)`; CLI `product-calc econ ...`; MCP tools with the same names.
- **Alternatives:** ChartMogul, Baremetrics, Stripe MCPs (only over their own data, their definitions); `lifetimes` archived; one 0★ newcomer.
- **Differentiation:** vendor-neutral, documented definitions table; AI cost-to-serve as a first-class metric.
- **Depends on:** none. Model prices are **inputs**, never a bundled price table (it would go stale).
- **Cost:** medium / low.
- **Value metric:** reference-test agreement; benchmark: share of pricing/economics answers whose numbers reconcile.
- **Decision:** first candidate for code (S2), **only if** the S0 premise test shows agents get numbers wrong with the skill alone. Otherwise `DEFINITIONS.md` covers the need. Note: AI cost tooling exists (LiteLLM, tokencost, Langfuse); our angle is cost-to-serve per plan and gross margin, not token pricing.

### 8. Pricing & Monetization
- **Skills:** `pricing`, `monetization-strategy`.
- **Deterministic:** price-change break-even, elasticity scenarios, tier and fence simulation, discount impact, regional price parity, margin after AI cost. **LLM:** value metric choice, packaging, communication.
- **Interfaces:** `economics.pricing.break_even(...)`, `economics.pricing.simulate(...)`.
- **Decision:** merge into 7 (same inputs, same users).

### 9. Growth Intelligence
- **Skills:** `growth-model`, `retention`, `conversion-optimization`, `product-analytics`.
- **Deterministic:** growth accounting (new, retained, resurrected, churned), loop throughput simulation. **LLM:** loop design, diagnosis.
- **Decision:** growth accounting, quick ratio and user states follow module 5 (definitions first, code only if S0 shows errors); loop design and diagnosis stay as skills.

### 10. Product Design
- **Skills:** `ux-research`, `ux-designer`, `ui-designer`, `design-system`.
- **Deterministic:** contrast ratios, token linting; both well served by axe, Lighthouse, Stylelint.
- **Decision:** skill only; point to those tools.

### 11. Product Delivery
- **Skills:** `plan-initiative`, `backend-engineer`, `frontend-engineer`, `e2e-runner`.
- **Alternatives:** Linear, Jira and GitHub MCPs; agents already plan and execute code.
- **Decision:** discard as a module.

### 12. AI Engineering
- **Skills:** `backend-engineer`, `llm-evals`, `ai-code-review`.
- **Deterministic:** cost per call, latency budgets; belongs with 7 (`ai_cost_to_serve`) and 13.
- **Decision:** merge.

### 13. AI Product Evals
- **Skills:** `llm-evals`.
- **Needs code?** Only the missing layer: paired statistics, judge-calibration metrics, starter configs.
- **Deterministic:** paired Δ with bootstrap CI, improved/flat/regressed, pass^k, Cohen's κ, cost per successful task. **LLM:** judging (via existing runners).
- **Interfaces:** `evalstats.compare(results.json)`, `evalstats.calibrate(human.csv, judge.csv)`; CLI `product-calc evals compare|calibrate`; promptfoo and Inspect AI templates.
- **Alternatives:** `claude plugin eval`, promptfoo, Inspect AI, DeepEval, Langfuse (runners and tracing). None report CIs or calibration.
- **Differentiation:** honest statistics + calibration for product rubrics; also powers our own skill benchmark.
- **Depends on:** runner JSON formats (they change; pin versions).
- **Cost:** low-medium / medium (adapter drift).
- **Value metric:** used in our own benchmark; external projects citing it.
- **Decision:** start as `evals/stats.py` in S1 for our own benchmark; package as `product_calc.evalstats` only if `product-calc` exists.

### 14. Go-to-Market
- **Skills:** `gtm-marketing-lead`, `positioning-and-messaging`, `seo-strategy-planner`, `strategic-storytelling`.
- **Needs code?** No.
- **Decision:** skill only; strengthen the "Launch" pipeline with a readiness checklist.

### 15. Decision Intelligence
- **Skills:** `product-leadership`, `feature-strategic-review`, `plan-initiative`, `product-strategy`.
- **Needs code?** Light: a decision-record schema (options, evidence, expected outcome, owner, review date) and scoring/EV helpers.
- **Deterministic:** schema validation, overdue reviews, prediction-vs-outcome scoring. **LLM:** framing options, writing the record.
- **Interfaces:** ledger `decision` records; `decisions.score/ev`; validator.
- **Alternatives:** ADR tooling (for architecture), Notion templates; nothing agent-native for product decisions.
- **Differentiation:** decisions that later get checked against outcomes.
- **Depends on:** ledger.
- **Cost:** low / low.
- **Value metric:** share of decisions with a scheduled review that actually gets one.
- **Decision:** S4, only if pipelines show demand.

### 16. Portfolio Management
- **Skills:** `product-leadership` (investment mix), `product-strategy`.
- **Deterministic:** allocation by bet type vs target, capacity vs commitments.
- **Decision:** merge into 15; first add a `portfolio-review` skill and see if anyone uses it.

### 17. Product Leadership
- **Skills:** `product-leadership`.
- **Decision:** skill only; benchmark it. This is the strongest differentiation in *knowledge*.

---

## Product knowledge graph → "product ledger"

**Idea:** connect evidence → objectives → metrics → hypotheses → experiments → decisions → outcomes so an agent can answer "why did we build this, and did it work?"

**Assessment:**
- Value is real for the primary user (leaders defending decisions).
- A graph database or service is premature: it needs a server, migrations, a UI and adoption before it pays off. Most teams already keep this in docs.
- The minimal version is a **file convention**: Markdown files with YAML front matter in a `product/` folder of the user's own repo, each with an `id`, a `type` and `links` to other ids. Skills write records as outputs; a validator checks links; the map code can render the graph.

**Proposed record types:** `evidence`, `insight`, `objective`, `metric` (with definition reference to `product-calc`), `hypothesis`, `experiment`, `decision`, `outcome`.

**Decision:** S4 at the earliest: schema first, pipelines emit records next, viewer only if users keep records. Merge Customer Intelligence (2) and Decision Intelligence (15) into it rather than building them separately.

---

## Lifecycle gaps beyond the 17

| Gap | Today | Recommendation |
|---|---|---|
| Instrumentation / tracking plan | Inside `product-analytics` | Keep there |
| Launch readiness, release notes | Partly in gtm skills | Add to the Launch pipeline as a gated checklist |
| Customer feedback operations (support tickets, NPS verbatims) | Not covered | Extend `market-mining` to local CSV exports; no package |
| AI cost monitoring in production | Not covered | Point to Langfuse; cost-to-serve math in `economics` |
| AI risk and compliance (EU AI Act risk class, DPIA) | `legal-terms` partly | Extend `legal-terms`; legal review required |
| Incident review / post-mortem | Not covered | Skip (well covered elsewhere) |
| Deprecation / sunsetting a feature | Not covered | Small skill later, if requested |
| Board and investor updates | `strategic-storytelling`, `saas-metrics-and-bizops` | Pipeline: economics → storytelling, numbers from code |
| Hiring and org design | `product-leadership` | Keep |

Add at most two skills (`portfolio-review`, optional `sunset`) in the next 90 days. Everything else is a pipeline or an extension.
