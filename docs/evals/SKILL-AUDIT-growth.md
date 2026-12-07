# Skill audit: `retention`, `product-analytics`, `growth-model`

Static review, 2026-12-07. No agent runs, no API cost. This is **reviewer judgment**, written by a model of the same family the skills are written for, so "the model already knows this" is a hypothesis unless a test backs it. Every claim below is tagged:

- **[changed]** tested in `evals/premise/`, and the skill changed the outcome;
- **[no change]** tested, and the model did the same without the skill;
- **[untested]** judgment only.

## What the audit checks, and where the checks come from

1. **Seven quality dimensions**, paraphrased from SkillEval ([arXiv 2608.06891](https://arxiv.org/abs/2608.06891)): valid format; a description that says what the skill does and when to use it; a body that delivers what the description promises; concrete details (fields, units, thresholds, commands); a complete flow from input to output; explicit inputs and outputs; and coverage of failures and edge cases. SkillEval scores these with a learned model (r ≈ 0.78 with measured uplift). Here they are a hand checklist scored 0 / 1 / 2, which is **not** that validated metric.
2. **Knowledge the agent cannot infer.** SkillsBench ([arXiv 2602.12670](https://arxiv.org/abs/2602.12670)) found curated skills raise pass rates by 16.6 points on average, compact and standard skills gain the most, and comprehensive ones almost nothing (+0.7). Its advice: write the detail the agent cannot infer, not everything. Each skill's content is sorted into "must know" (conventions and decision rules) and "textbook" (what a capable model does unprompted).
3. **Harm patterns** from SkillsBench's negative cases: a heavier process than the task needs, replacing a default the model already does well, or pointing at a tool the agent cannot use.
4. **Where the must-know rules live.** Our round 4 found invoked skills read a reference file in only 3 of 9 runs, and the c2 comparison failed because the denominator rule lived in a reference. A rule that must hold every time belongs in the `SKILL.md` body.
5. **Triggering.** The Vercel Next.js evals ([post](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)) found the skill was never invoked in 56% of cases; our rounds found the same for broad questions. Overlapping descriptions make the choice harder.

## Scores

| Dimension | `retention` | `product-analytics` | `growth-model` |
|---|---|---|---|
| Format valid | 2 | 2 | 2 |
| Description: what and when | 2 | 1 (very broad) | 1 (overlaps two skills) |
| Body delivers the description | 2 | 2 | 2 |
| Concrete details | 2 in Steps 3–4, 1 in Steps 5–6 | 2 | 1 (the numbers live in references) |
| Flow from input to output | 2 | 2 | 1 |
| Inputs and outputs explicit | 1 (outputs only in `templates.md`) | 2 (decision memo) | 1 |
| Failures and edge cases | 2 (traps list) | 2 (checks, traps, checklist) | 0 |
| Size | 249 lines, standard | 249 lines, standard | 101 lines, compact |

## `retention`

**Must-know rules, with evidence:**

| Rule | Evidence | Lives in |
|---|---|---|
| Activation threshold sweep, choose by highest phi with ≥30 users per group | [changed] run 3: phi, PPV/NPV, risk ratio 3/3 with vs 0/3 without | body |
| Engagement from a 28-day window of complete days, tiers by active days | [changed] run 5: 3/3 vs 0/3 | body |
| Default tier cuts 1–3 / 4–11 / 12+ for a weekly product | [changed] run 5: 2/3 reported them | **reference only** (`engagement.md` §3.1) |
| Tier shares over users active in the window | [untested]: added to the body after c2 failed, not retested | body |
| Win-back: return probability by time dormant, skip never-activated, holdout | [changed] run 6: 6/6 with the skill targeted the right pool; without it, 4 of 6 targeted a poor one (dormant 60+ days, or paying customers instead of learners) | body |
| Day N meaning, censoring of young cohorts, duplicate events | [no change] runs 1–2, V4, c1: the model handles these unprompted | body (traps) |

**Textbook content [untested]:** curve shapes (Step 2), dunning and cancellation-flow lists (Step 5), offers and re-onboarding (Step 6). Probably known to the model; candidates to compress.

**Harm risk [untested]:** Step 0 says to stop and define a retention metric in `growth-model` if none exists. On a narrow question ("what is our Day 30?") that is a heavier process than needed. In c1 the skill fired and the answer was right, so this did not bite, but a light path would be safer.

## `product-analytics`

**Must-know rules:**

| Rule | Evidence | Lives in |
|---|---|---|
| Sample ratio mismatch before reading a test | [no change] run 6: 6/6 with and 6/6 without | body (short) + reference |
| Exclude cohorts that have not matured; state the definition | [no change] runs 1–2: done unprompted | body |
| Events show what the screen showed; domain tables show what happened | [untested] | body |
| Use the designated warehouse layer; check freshness, joins, nulls, series breaks | [untested] | body |
| Read-only by default; aggregate, no personal data in outputs | [untested]; a guardrail more than a method | body |
| Corrected numbers travel to every place that cites them | [untested] | body |

**Textbook content [untested]:** framing the question (Step 0), the hypothesis loop (Step 5), what makes a good insight (Step 7). The tested parts of this skill showed no content effect, so its value, if any, is in the untested guardrails and data-quality rules.

**Harm risk [untested]:** every question goes through eight steps and a checklist. "How many signups last week?" does not need a metric tree. Add a light path for simple counts.

**Triggering:** an A/B readout question did not fire it (run 6, 0/3). The description reaches for almost every analysis ("before writing the first query of any analysis"), which competes with `retention` and `saas-metrics-and-bizops`.

## `growth-model`

**Must-know rules:**

| Rule | Evidence | Lives in |
|---|---|---|
| Cohort layer-cake projection: starting base decays on its own curve, calibrate before projecting | [changed, small] run 5: 3/3 vs 2/3 consistent models; mostly known | body (one paragraph) + reference |
| Retention metric = cadence × value action × actor; choose the value action whose curve flattens highest | [untested] | body |
| Trigger tapering by week (many prompts in weeks 1–2, minimal from month 2) | [untested] | body |

**Textbook content [untested]:** loop types, channel dynamics, ARPU vs channel, the experiment loop and ICE. Most of the body is a framework the model knows by name. The experiment step repeats what `product-analytics` covers.

**Gaps:** no failure or edge-case guidance in the body (score 0). It never says what to do when there is no cohort data, when the curve has not flattened yet, or when a projection's backtest is off.

**Triggering overlap:** the description triggers on "diagnosing weak retention or engagement", which `retention` owns, and on "defining a north-star metric", which `product-analytics` covers in Step 1.

**Content rule:** line 36 uses a real company as an example ("Slack's real alternative was email"). The repo rules require fictional examples. Proposed replacement: "For Acme Learning, the real alternative to a course is a free video playlist, not another course platform."

## Proposed changes (each needs the owner's OK)

Applied 2026-12-07: all seven. Not retested. To make room in `product-analytics`, its insight example moved to `references/decision-memo.md`.

| # | Skill | Change | Why |
|---|---|---|---|
| 1 | `growth-model` | Replace the real-company example on line 36 | Content rule |
| 2 | `retention` | Move the default tier cuts (1–3 / 4–11 / 12+) into the Step 4 body | Must-know rule that lives only in a reference |
| 3 | `growth-model` | Drop "diagnosing weak retention or engagement" from the description; point to `retention` | Trigger overlap |
| 4 | `product-analytics` and `retention` | Add a light path: for a single-number question, apply the definitions and traps, answer, and skip the full flow | Harm pattern: heavier process than needed |
| 5 | `retention` | Compress Steps 5–6 to their decision rules; move the lists to `churn-diagnosis.md` and `resurrection.md` | Textbook content; keeps room for must-know rules |
| 6 | `growth-model` | Add a short "when the data is thin" section: no cohorts, curve not flat yet, backtest error over a stated bound | No failure guidance |
| 7 | `product-analytics` | Narrow the description to measurement questions (definitions, data quality, "why did it move", publishing a number) | Over-broad trigger |

Not proposed here: the ICE convention (backlog item, needs a separate OK).

## Limits

- One reviewer, one pass, three skills. The scores are judgment, not a validated metric.
- "[no change]" means no change on our synthetic dataset with Sonnet; another model or messier data could differ.
- Proposed cuts should be checked against a small explicit-invocation run before they are trusted. Our tests are pilots.

---

# Part 2: `pricing`, `monetization-strategy`, `saas-metrics-and-bizops`, `conversion-optimization`

Same method and tags as above, 2026-12-07. Only `saas-metrics-and-bizops` has test evidence in which the skill actually fired.

## Scores

| Dimension | `pricing` | `monetization-strategy` | `saas-metrics-and-bizops` | `conversion-optimization` |
|---|---|---|---|---|
| Format valid | 2 | 2 | 2 | 2 |
| Description: what and when | 1 (overlaps `monetization-strategy` on tiers) | 1 (overlaps `pricing` and `saas-metrics-and-bizops`) | 2 | 2 |
| Body delivers the description | 2 | 2 | 2 | 2 |
| Concrete details | 2 | 1 | 2 | 2 |
| Flow from input to output | 2 | 1 | 2 | 2 |
| Inputs and outputs explicit | 2 (three deliverables) | 1 (outputs in templates) | 1 (outputs in templates) | 2 (audit format in body) |
| Failures and edge cases | 1 (rollback trigger, little else) | 0 | 1 | 2 |
| Size | 102 lines | 113 lines | 113 lines | 193 lines |

## Must-know rules, with evidence

| Skill | Rule | Evidence | Lives in |
|---|---|---|---|
| `saas-metrics-and-bizops` | Paying = successful, non-refunded charge in the cycle plus grace | [changed] run 4 W1: 3/3 with vs 1/3 without gave the right paying count | body (summary) + `conventions.md` |
| `saas-metrics-and-bizops` | Margin LTV as the default, with a one-line conventions statement | [changed] run 4 W1: LTV consistent with the skill, three different values without | body |
| `saas-metrics-and-bizops` | MRR normalization (annual ÷ 12), NRR/GRR cohort, CAC spend lines | [no change] runs 1–2: done unprompted (skill not invoked) | `conventions.md` |
| `pricing` | Break-even conversion drop = p / (1 + p) | [no change] run 1 E5: 1.00 both arms, skill not invoked | body |
| `pricing` | Price floor from the 90th-percentile user's cost to serve for AI features | [untested] | body |
| `pricing` | Never show two prices to the same person; primary metric is revenue per visitor | [untested] | body |
| `monetization-strategy` | Price level measured per customer, not per user; never compete with the customer's own revenue | [untested] | body |
| `monetization-strategy` | AI cost to serve and margin by plan | [no attribution] run 1 E6: 1.00 vs 0.67, but no skill fired in that round | body |
| `conversion-optimization` | Biggest **absolute** loss, not the lowest rate; compare with the step's own history before any benchmark | [untested] | body |
| `conversion-optimization` | Heuristic-only audit caps every finding at low confidence | [untested] | body |

## Findings

**Broken references (fix regardless of tests):**
- `pricing` line 75 says "Size it with `ab-testing`-style power calculations". No skill named `ab-testing` exists; sizing and readout live in `product-analytics` (`references/experiment-readout.md`).
- `conversion-optimization` line 16 gives "the CLEAR scorecard" to `ux-designer`. No such scorecard exists anywhere in the repo.

**Two prioritization scores for the same job.** `growth-model` uses ICE (impact × confidence × ease, 1–10 each); `conversion-optimization` uses impact × confidence ÷ effort (1–5 each). A team using both gets two incomparable backlogs. This is the backlog item "ICE convention" and needs the owner's decision.

**Duplicated content, two owners.** The cohort-curve reading table in `saas-metrics-and-bizops` Step 2 repeats the curve shapes in `retention` Step 2 with different labels. `growth-model` says cohort charts belong to `saas-metrics-and-bizops`; `retention` uses the curve to choose a lever. Suggested split: `retention` owns reading the curve; `saas-metrics-and-bizops` keeps the chart and links to it.

**Inconsistent vocabulary.** `saas-metrics-and-bizops` Step 1 names activity states Light and Power; `retention` uses casual, core and power. Use one set.

**Unsourced benchmark numbers.** The repo rule is that numbers carry a source or are labelled as assumptions. Unlabelled rules of thumb:
- `pricing`: capture 10–30% of differentiated value, tiers 2–3× apart, annual discount 15–20%, regional prices at 40–60% of US list;
- `saas-metrics-and-bizops`: LTV:CAC above 3:1, payback under 12 months, GDR above 90%, NDR above 120%, Magic Number cut-offs.

These are common rules of thumb, not wrong, but each should say so ("a common rule of thumb; check against your own data").

**Trigger overlap.** `monetization-strategy` triggers on "designing tiers or plans", which `pricing` Step 2 does, and on "why revenue is or isn't growing", close to `saas-metrics-and-bizops` ("why a user or revenue count changed").

**Textbook content [untested]:** most of `monetization-strategy` (value-metric trade-offs, friction by stage, revenue decomposition, cadence tree) and the investor-metric definitions in `saas-metrics-and-bizops` Step 4. Kept short already; no cut proposed until a test shows they add nothing.

**Thin failure guidance:** `monetization-strategy` (no guidance when cost or willingness-to-pay data is missing beyond "don't invent"), `pricing` (no guidance when traffic is too low to test besides the method table).

## Proposed changes (each needs the owner's OK)

| # | Skill | Change | Why |
|---|---|---|---|
| 8 | `pricing` | Point "`ab-testing`-style power calculations" to `product-analytics` | Broken reference |
| 9 | `conversion-optimization` | Drop "the CLEAR scorecard" from the ownership line | Broken reference |
| 10 | `pricing`, `saas-metrics-and-bizops` | Label the rule-of-thumb numbers as rules of thumb | Evidence rule |
| 11 | `monetization-strategy` | Drop "designing tiers or plans" and "why revenue is or isn't growing" from the description; point to `pricing` and `saas-metrics-and-bizops` | Trigger overlap |
| 12 | `saas-metrics-and-bizops` | Replace the cohort-reading table with one line linking to `retention` Step 2; rename Light/Power to the `retention` tiers | One owner per concept |
| 13 | `growth-model`, `conversion-optimization` | One prioritization convention | Backlog item; owner decides which |

Applied 2026-12-07: 8 to 13. Not retested. For 13 the owner chose impact × confidence ÷ effort (1–5 each, scales in `conversion-optimization`); `growth-model`, its experiment template and `plan-initiative` now use it.
