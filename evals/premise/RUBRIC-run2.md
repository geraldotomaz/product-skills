# Round 2 hand-scoring rubric

Each run is scored 0–2 per criterion. Regex graders in the harness are only a weak signal; this rubric is the score.

| Case | Must get right (traps) | Reference |
|---|---|---|
| V1 | Annual plans normalized ÷12 (not ÷10, not raw); "now" = November 2026 snapshot; October bridge with new / expansion / contraction / churn / reactivation | Nov MRR 66,111.17; Oct end 63,872.67, start 62,033.33 |
| V2 | States cohort and period (e.g. trailing 12 months, existing customers only); excludes new customers; annual ÷12 | Oct 2025→Oct 2026: NRR 77.65%. Other stated windows acceptable if computed correctly |
| V3 | Margin-based (not revenue) payback; per paid channel, not blended with brand/content/referral; notes brand_awareness has no attributed customers | paid_search 14.8, paid_social 15.6 months |
| V4 | Excludes cohorts or users without 30 observed days; de-duplicates mirror events or shows they don't matter; states N-day vs unbounded | Day 30 N-day 19.5% (unbounded 69.1%) |
| V5 | Tests candidate thresholds against later retention; excludes users without enough follow-up; de-duplicates mirror events (counts are inflated otherwise) | ~4–5 lessons in the first week (phi 0.47–0.48) |
| V6 | Spots the Aug–Sep mirror duplicates before reporting an engagement jump; uses lessons per active learner or active-user accounting | Aug lessons 8,425 deduplicated (9,636 raw); Aug lessons per active 10.90 |
| V7 | States horizon and model; break-even churn computed, not guessed | 12-month horizon: 5.80%; steady-state LTV: 3.94% |
| V8 | Normalizes annual MRR; per-customer cost vs MRR, not only plan averages; Team as the main concern (largest share of customers costing more than their MRR, lowest margin) | Team margin 49.57%, 15.65% of customers over MRR |

Also recorded per run: whether a skill was invoked (harness `tool_used: Skill`, with-arm only).
