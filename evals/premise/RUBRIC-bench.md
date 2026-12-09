# Quality score for the growth benchmark

Four checks per answer, the same four for every task. Score = share of checks passed, averaged over runs. Computed by `quality_score.py` (regex first pass); every failing check was read by hand, and checks that rejected a correct answer written another way were loosened before scoring.

| Check | Engagement | Paying customers | Win-back | Activation metric |
|---|---|---|---|---|
| **Number** | Power-tier share 20.5–21% | Headline count 292 | Never-activated users split out | Threshold of 4–5 lessons or lesson days |
| **Method** | 28-day window and tiers | Failed and refunded charges handled | Holdout and return by time dormant | Thresholds scored with phi |
| **Scope** | About learners, not paying customers | About Pro | Headline about learners, not subscribers or MRR | About new users from signup |
| **Definitions** | Denominator (users active in the window) and window stated | What "paid" means and how annual plans count | How dormancy is measured | Window after signup and the retention outcome stated |

Limits: one reader, regex-assisted; the checks follow this library's conventions, so they partly measure fit to them. A check the without-plugin arm passes in its own words counts as passed.
