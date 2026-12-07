# Skill audit: gtm (`positioning-and-messaging`, `gtm-marketing-lead`, `seo-strategy-planner`, `strategic-storytelling`)

Static review, 2026-12-07, same method as `SKILL-AUDIT-growth.md`. **None of these skills has test evidence**, so every judgment here is [untested]. Scores are reviewer judgment (0 / 1 / 2), not a validated metric.

## Scores

| Dimension | `positioning-and-messaging` | `gtm-marketing-lead` | `seo-strategy-planner` | `strategic-storytelling` |
|---|---|---|---|---|
| Format valid | 2 | 2 | 2 | 2 |
| Description: what and when | 2 (names its hand-off) | 2 (names its input) | 2 | 2 |
| Body delivers the description | 2 | 1 ("splitting a marketing budget" gets one sentence) | 2 | 2 |
| Concrete details | 2 | 1 | 2 | 2 |
| Flow from input to output | 2 | 2 | 2 | 2 |
| Inputs and outputs explicit | 1 (outputs in templates) | 2 (Mode A output format) | 1 (no deliverables section) | 1 (outputs in templates) |
| Failures and edge cases | 1 | 1 | 1 | 1 |
| Size | 78 lines | 71 lines | 70 lines | 94 lines |

All four are compact, the size SkillsBench found works best. The weak spot is the same in all four: almost no guidance for when inputs are missing or contradict each other.

## Must-know content vs textbook

| Skill | Likely must-know (conventions and decision rules) | Likely textbook |
|---|---|---|
| `positioning-and-messaging` | One primary lead and at most two secondary; the four lead types and when each fits; the message cut from ~500 to ~150 words to a ~5-word headline; independent drafts from 5–6 stakeholders as a pressure test; measurement plan built backwards from the retention metric | What an audience, pain and alternative are |
| `gtm-marketing-lead` | Output format (content first, then `---` and assumptions); no invented proof; anti-segments always listed; personalization only if a holdout shows incremental lift | Writing copy, the six touchpoint families, targeting methods |
| `seo-strategy-planner` | Top-down sizing from competitors' non-branded traffic; competitor filter (keyword overlap, authority gap); topic = one intent, one page; ten-part brief; a fixed list of target questions to measure AI-answer share | Generic on-page optimization order |
| `strategic-storytelling` | Three gates with a GO / REWORK / KILL verdict; how finished the story should be for each stakeholder approach (30–50% to 95–100%); approach by stance and importance | Seven-beat arc, rehearsal advice |

## Findings

**Three markers for the same thing.** Missing evidence is marked `[NEEDS EVIDENCE]` in `positioning-and-messaging`, `[PROOF NEEDED]` in `gtm-marketing-lead` and `[NEEDS DATA]` in `strategic-storytelling`. Work that flows from positioning into copy and pitches should carry one marker so a reviewer can search for it.

**`seo-strategy-planner` assumes an existing site.** Step 2 starts from Search Console queries and "existing topical authority". A new domain has neither, and the skill does not say what to do then (start from competitor topics and the ICP's questions, and lower the sizing target).

**Unlabelled numbers in `seo-strategy-planner`.** The 0.5 discount on conversion for organic traffic, the authority gap of 10–15 points, the 50% keyword overlap, the 500-searches floor and the year-3 ramp are working assumptions, not evidence. The skill's own "data honesty" rule covers tool numbers but not these. Label them as adjustable defaults.

**Unlabelled number in `gtm-marketing-lead`.** The 10–20% holdout is a rule of thumb; the size should come from the lift you need to detect (`product-analytics` covers sizing).

**Budget split is promised but thin.** `gtm-marketing-lead`'s description triggers on "splitting a marketing budget"; the body gives one sentence (always-on, test-and-learn, long-term) with no rule for the split. Either add a default split with its reasoning or drop the trigger phrase.

**No deliverables section in `seo-strategy-planner`.** The other three end with their templates; this one has the brief format inline but no named outputs for sizing and roadmap.

**Content rules:** no real company examples, no course or author names, no secrets. ChatGPT, Perplexity and Google appear only as the AI-answer platforms being measured, which is the subject, not an example.

## Proposed changes (each needs the owner's OK)

| # | Skill | Change | Why |
|---|---|---|---|
| 14 | all four gtm skills | One marker for missing evidence: `[NEEDS EVIDENCE]` | Consistency across the hand-off |
| 15 | `seo-strategy-planner` | Add a "new domain" path in Step 2 | Missing edge case |
| 16 | `seo-strategy-planner` | Label the sizing numbers as adjustable defaults | Evidence rule |
| 17 | `gtm-marketing-lead` | Holdout size from the lift to detect, linking `product-analytics`; drop or fill the budget-split trigger | Evidence rule; description promises more than the body |
| 18 | `seo-strategy-planner` | Add a short deliverables list (opportunity sizing, topic plan, content brief, page diagnosis, 12-month roadmap) | Outputs not named |

Applied 2026-12-07: 14 to 18. Not retested. For 17 the budget-split trigger was dropped rather than filled with an unsupported rule.
