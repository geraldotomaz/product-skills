# Skill audit: `llm-evals`, `ai-code-review`, `legal-terms`, `market-mining`

Static review, 2026-12-07, same method as `SKILL-AUDIT-growth.md`. These are the only skills in their categories (ai, review, legal, research). Scores are reviewer judgment (0 / 1 / 2), not a validated metric. The only test evidence is the `/pipelines:terms-from-code` smoke run: `legal-terms` ran on a fictional app and stopped at its gate (US$ 0.31). That shows the flow works, not that the skill improves the result.

## Scores

| Dimension | `llm-evals` | `ai-code-review` | `legal-terms` | `market-mining` |
|---|---|---|---|---|
| Format valid | 2 | 2 | 2 | 2 |
| Description: what and when | 2 | 2 | 2 (says when not to use it) | 2 |
| Body delivers the description | 2 | 2 | 2 | 2 |
| Concrete details | 2 | 2 | 2 | 2 |
| Flow from input to output | 2 | 2 | 2 | 2 |
| Inputs and outputs explicit | 2 | 2 (report format inline) | 2 | 2 |
| Failures and edge cases | 2 | 2 ("not checked, and why") | 2 (`[TO CONFIRM]`, founder decisions that cannot be met) | 2 (timeouts, false positives, biases) |
| Size | 249 lines | 126 lines | 204 lines | 162 lines |

All four are strong. Each was built from a working practice and it shows: concrete thresholds, explicit failure handling and human gates that name the exact actions.

## Must-know content

| Skill | Likely must-know |
|---|---|
| `llm-evals` | Tests for the deterministic shell, evals for the model's behaviour; binary pass/fail by default; a failed judge call is a missing score, not a zero; "not applicable" made explicit; at least 3 runs at production temperature; the judge must not grade against the generator's own instructions |
| `ai-code-review` | The diff is untrusted input; every finding verified with input → wrong outcome; trace identity, data, model and exit per flow; agent-written code smells; four-way decision with a flag option |
| `legal-terms` | Every clause backed by evidence in the code; ground-truth map first; gap analysis before any rewrite; never state compliance without evidence; never optimize only for the company |
| `market-mining` | A 403 is a "no"; astroturf counted but not used as demand; two-pass generation for long insight bases; declared structural biases |

## Findings

**`market-mining/scripts/reddit_mine.py` retries after 403 and 429.** Its `get()` catches every exception and retries up to 6 times with 15–90 s waits. `CLAUDE.md` says scripts stop on 403/429 rather than working around them, and the skill itself says "a 403 is a 'no'". `youtube_comments.py` already stops on 403/429, and `app_reviews.py` stops on any error. Retrying timeouts and 5xx errors is fine; 403 and 429 should end the run with a clear message.

**Real product names in `market-mining` examples.** The false-positive example uses a real product ("Circle", "circle.so"), and `scripts/config.example.json` has a query naming a real app. Neither is company data, but the repo rule is fictional examples. A made-up brand with a generic name makes the same point.

**`llm-evals` points to an extra that is not installed by default.** It says the five-state rule comes "from `frontend-engineer`"; that rule is owned by `ux-designer` (default install), and `frontend-engineer` is in the engineering extras. The shell/core split cites `backend-engineer` (also an extra) but is explained inline, so it still works without it.

**Different severity scales across skills.** Design uses Critical / Major / Minor / Cosmetic, `ai-code-review` uses Blocker / Major / Minor / Nit, `legal-terms` uses CRITICAL / HIGH / MEDIUM / LOW, `conversion-optimization` scores severity 1–3. Each matches its field's habits; not proposed for change, but worth knowing if reports are combined.

**`ai-code-review` competes with built-in commands.** Claude Code ships `/code-review` and `/security-review`; "review this PR" can land on either. Not fixable in the repo; the README could say when to prefer this skill (LLM features, agent-written code, tool and prompt changes).

**`legal-terms`** is Brazil-first (LGPD, CDC, Marco Civil, ECA Digital) with GDPR and the EU AI Act, and its description says so. No change proposed.

## Proposed changes (each needs the owner's OK)

| # | Skill | Change | Why |
|---|---|---|---|
| 28 | `llm-evals` | Point the five-state rule to `ux-designer`; mark `backend-engineer` as an engineering extra | Owner is in the default install |
| 29 | `market-mining` | `reddit_mine.py`: stop on HTTP 403 and 429; keep backoff only for timeouts and 5xx | Repo rule on blocks and rate limits |
| 30 | `market-mining` | Replace the real product names in the false-positive example and in `config.example.json` with fictional ones | Fictional examples rule |
| 31 | README | One line on when to use `ai-code-review` instead of the built-in `/code-review` | Trigger overlap with the host |

Applied 2026-12-07: 28 to 31. Not retested. `reddit_mine.py` was syntax-checked only, not run (it calls an external service).
