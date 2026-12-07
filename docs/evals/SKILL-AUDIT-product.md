# Skill audit: product (`ai-product-manager`, `feature-strategic-review`, `plan-initiative`, `product-strategy`, `product-leadership`)

Static review, 2026-12-07, same method as `SKILL-AUDIT-growth.md`. **None of these skills has test evidence**; every judgment is [untested]. Scores are reviewer judgment (0 / 1 / 2), not a validated metric.

## Scores

| Dimension | `ai-product-manager` | `feature-strategic-review` | `plan-initiative` | `product-strategy` | `product-leadership` |
|---|---|---|---|---|---|
| Format valid | 2 | 2 | 2 | 2 | 2 |
| Description: what and when | 1 (overlaps two skills) | 1 (overlaps `ai-product-manager`) | 1 (overlaps `ai-product-manager`) | 2 | 2 |
| Body delivers the description | 2 | 2 | 2 | 2 | 2 |
| Concrete details | 1 | 2 (file map by layer) | 1 (mostly pointers) | 2 | 2 |
| Flow from input to output | 2 | 2 | 2 | 2 | 2 |
| Inputs and outputs explicit | 2 | 2 (output skeleton inline) | 2 (plan skeleton inline) | 2 | 2 |
| Failures and edge cases | 1 | 0 | 1 (gates) | 2 (pitfalls) | 2 (pitfalls) |
| Size | 106 lines | 103 lines | 119 lines | 150 lines | 124 lines |

`product-strategy` and `product-leadership` are the strongest: explicit decision rules, pitfalls, and a human checkpoint that lists what is sensitive.

## Must-know content vs textbook

| Skill | Likely must-know | Likely textbook |
|---|---|---|
| `ai-product-manager` | Rule-based problems get deterministic code, not AI; spec quality bar (state matrix, contracts crossed, performance budget, telemetry, recovery); P0 / P1 / V2 / Cut with a launch-ready / beta-ready / needs-work verdict | Generic PM stages, chat vs structured UI basics |
| `feature-strategic-review` | Map the code by layer before judging; cite a file for every code finding; each issue appears once, under its highest priority | — (it orchestrates other skills) |
| `plan-initiative` | Depth choice (quick, full, end to end); stop at REWORK or KILL; skip sections for phases not run | Phase summaries repeat other skills |
| `product-strategy` | The depth test (surface vs deep question per choice); evidence tags measured / inferred / assumed; sequencing rules (core before expansion, reversible first); fit × evidence matrix for expansion | Definitions of moats |
| `product-leadership` | One decider; scoring formulas only inside chosen objectives; outcomes plus deliverables, commitments vs stretch; name the type of ask; people decisions stay with the human | Directive vs supportive style |

## Findings

**Two verdict sets for one document.** `plan-initiative` reads the Opportunity Brief from `ai-product-manager` and gates on GO / REWORK / KILL (as does `strategic-storytelling`). `ai-product-manager` writes that same brief with Pursue / Defer / Kill. A run that chains them gets a verdict the gate does not recognize.

**"Three validation tests" defined only in a reference.** `ai-product-manager` Step 4 asks "which of the three validation tests (strategic fit, user value, business value) is weakest", but the tests are defined only in `references/four-stages.md`. The body's own Step 2 uses a different trio, the three lenses (user value, user alignment, business value). `plan-initiative` Phase 1 uses the first trio. Two similar trios in one skill invite mix-ups; state both in the body with their purpose (opportunity vs AI screen).

**Orchestrators point at "a UX review skill, if one is installed".** `feature-strategic-review` Phase 5 and `plan-initiative` Phase 8 say this, but the repo ships `ux-designer` and `ui-designer`. `plan-initiative` Phase 6 also hands off to "engineering" without naming `backend-engineer`, `frontend-engineer` or `ai-code-review`.

**Trigger overlap among three skills.**
- "reviewing a feature before launch" (`ai-product-manager`) vs "audit whether a shipped area is launch-ready" (`feature-strategic-review`);
- "deciding whether an AI feature is worth building" (`ai-product-manager`) vs "a quick 'is this worth pursuing?' assessment" (`plan-initiative`).

Suggested split: `ai-product-manager` for one AI feature on paper (opportunity, design, spec, spec review); `feature-strategic-review` for a feature that exists in code; `plan-initiative` for a new initiative across functions.

**Wrong owners in `product-leadership`.** Its ownership line gives "metric definitions and cohort analysis" to `saas-metrics-and-bizops`. Metric definitions and metric trees belong to `product-analytics`; reading cohort curves now belongs to `retention`. Its scoring rule mentions reach × impact × confidence ÷ effort; the repo convention is impact × confidence ÷ effort (`conversion-optimization`).

**Original-company defaults in `ai-product-manager`.** "Product principles (defaults)" includes "Simple for the supply side: users 'offer' something, they don't 'build' it. One-click generation with an approve/reject step." That is one creator platform's principle, not a generic default. No private data, but it reads as house rules.

**`feature-strategic-review` has no failure guidance.** It does not say what to do when the feature's code cannot be bounded, when there are no tests or analytics, or when product context docs are missing (the verdict should be capped and the gaps listed).

**Content rules:** no real company examples, course names or secrets found. Examples use Acme Learning.

## Proposed changes (each needs the owner's OK)

| # | Skill | Change | Why |
|---|---|---|---|
| 19 | `ai-product-manager` | Opportunity Brief verdict becomes GO / REWORK / KILL (body and template) | One verdict set across the chain |
| 20 | `ai-product-manager` | Define the three validation tests in the body next to the three AI lenses, each with its purpose | Must-know rule only in a reference; two trios confused |
| 21 | `feature-strategic-review`, `plan-initiative` | Name `ux-designer` / `ui-designer` for UX review, and `backend-engineer`, `frontend-engineer`, `ai-code-review` for the engineering hand-off | Skills exist in the repo |
| 22 | `ai-product-manager`, `feature-strategic-review`, `plan-initiative` | Rewrite the three descriptions around the split above | Trigger overlap |
| 23 | `product-leadership` | Fix the ownership line (`product-analytics`, `retention`); align the scoring formula with the repo convention | Wrong owners |
| 24 | `ai-product-manager` | Make the product principles generic, or label them as an example from Acme Learning | House rules presented as defaults |
| 25 | `feature-strategic-review` | Add a short "when evidence is missing" rule: list the gaps and cap the verdict at beta-ready or needs-work | No failure guidance |

Applied 2026-12-07: 19 to 25. Not retested. Descriptions keep the "Use when" form the validator requires.
