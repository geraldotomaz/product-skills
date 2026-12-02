# Evaluation strategy

Two different questions, two different evaluation tracks. Do not mix them.

| Track | Question | Who cares | Tooling |
|---|---|---|---|
| **A. Skill uplift** | Does installing this skill make an agent produce better product work than the same agent without it? | Users deciding whether to install; the project deciding what to keep | `claude plugin eval` (runner) + our stats script + calibrated rubrics |
| **B. AI product evals** | Is *the user's* AI feature (copilot, agent, RAG) good enough to ship? | Teams building AI products | The `llm-evals` skill + an existing framework (promptfoo, Inspect AI or DeepEval) + our calibration kit |

## Principles

1. **Integrate runners; build only the missing layer.** Running agents in sandboxes, grading, judging and CI exit codes already exist (`claude plugin eval`, promptfoo, Inspect AI). What does not exist is (a) product-work tasks with calibrated rubrics and (b) honest statistics on top of the runners' output.
2. **Deterministic checks first.** Anything that can be checked with code is: required sections, numbers that reconcile, assumptions labelled, no invented data versus the provided fixture, calculation results matching **hand-worked answer keys** (never answers produced by our own tools).
3. **LLM judges only with calibration.** Binary criteria, a judge model different from the agent, pairwise blind comparisons in both orders, and measured agreement with human labels before the judge is trusted.
4. **Report uncertainty and harm.** Paired per-task deltas with confidence intervals, plus counts of tasks that improved, stayed flat and regressed. A skill that makes 1 in 5 tasks worse must say so.
5. **No single-run claims.** Nothing is published from fewer than 5 trials per task per arm.
6. **Cost is a metric.** Token and dollar deltas are reported next to quality; a skill that adds 30% cost for no measured gain is a regression.

## Why this matters (prior evidence)

Public benchmarks on *coding* tasks show skill uplift is uneven and sometimes negative:

- SkillsBench (arXiv:2602.12670) reports curated skills helping on average, with large variation by domain, some tasks getting worse, and long "comprehensive" skills underperforming focused ones.
- SWE-Skills-Bench (arXiv:2603.15401) reports most public software-engineering skills showing no significant effect.
- A study of AGENTS.md context files (arXiv:2602.11988) reports little or negative benefit and higher cost.

No public benchmark measures skill uplift on open-ended **product** work (pricing recommendations, PRDs, retention diagnoses). That is the gap this project can fill credibly, and it applies pressure on our own skills: several are long (240+ lines), which the evidence suggests can hurt.

Figures above are as reported by those papers; versions of the papers differ, so the repo cites them without restating headline percentages.

## Track A: skill uplift (see `BENCHMARK-METHODOLOGY.md`)

- Runner: `claude plugin eval` with-vs-without ablation (experimental API; pin the Claude Code version), cases stored next to each skill (`skills/<cat>/<skill>/evals/`). The S0 premise test is run by hand before any of this.
- Cross-agent replication later: a promptfoo config running the same cases on another harness.
- Stats: `evals/stats.py` (stdlib; later `product_calc.evalstats` if that package exists) reads the runner's JSON and outputs paired Δ, 95% CI (task-level bootstrap), improved/flat/regressed, pass^k, token and cost Δ.
- Published as `evals/reports/<date>-<skill>.md` with model, judge and harness versions pinned, plus transcripts.

## Track B: AI product evals

Keep `llm-evals` as the method. Add, as small companion assets rather than a new framework:

- **Judge calibration kit:** a script that takes human labels and judge verdicts and prints per-criterion agreement (Cohen's κ, TPR/TNR) and drift between judge versions.
- **Templates:** promptfoo and Inspect AI starter configs that implement the skill's golden-set structure (multi-turn scenarios, tool-call expectations, adversarial turns).
- **Cost per successful task** as a first-class metric in the templates.

We do **not** build our own runner, provider adapters, red-team generator or tracing. promptfoo, Inspect AI, DeepEval and Langfuse already do these well.

## Ongoing regression

- Every PR that changes a `SKILL.md` runs that skill's deterministic cases in CI (cheap, no LLM judge).
- The full with/without benchmark runs manually or on a schedule with a cost cap (`--max-cost-usd`), never on every push.
