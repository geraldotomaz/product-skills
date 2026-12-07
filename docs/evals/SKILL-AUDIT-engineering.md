# Skill audit: engineering extras (`backend-engineer`, `frontend-engineer`, `e2e-runner`)

Static review, 2026-12-07, same method as `SKILL-AUDIT-growth.md`. **No test evidence**; every judgment is [untested]. Scores are reviewer judgment (0 / 1 / 2), not a validated metric. These skills are stack-specific and not in the default install.

## Scores

| Dimension | `backend-engineer` | `frontend-engineer` | `e2e-runner` |
|---|---|---|---|
| Format valid | 2 | 2 | 2 |
| Description: what and when | 2 | 2 | 2 |
| Body delivers the description | 2 | 2 | 2 |
| Concrete details | 2 | 2 | 2 |
| Flow from input to output | 2 | 2 | 2 |
| Inputs and outputs explicit | 2 ("done means" list) | 2 ("done means" list) | 2 (spec checklist) |
| Failures and edge cases | 2 (silent-failure checklists) | 2 (two named traps) | 2 (flaky playbook) |
| Size | 89 lines | 82 lines | 160 lines |

## Must-know content

This is the kind of content SkillsBench found most useful: quirks and invariants an agent cannot infer from general knowledge.

| Skill | Examples |
|---|---|
| `backend-engineer` | A registry decorator in a module nobody imports fails only at send time; a queue no worker consumes looks like "emails never send"; a bare `.delay()` outside a worker can bind to the wrong broker; JSONB round-trip leaks (UUID, datetime, Decimal) |
| `frontend-engineer` | A copilot running under a shared identity must never use its own context id as the target; an iframe can steal focus from a parent modal; a stored derived value cannot say "untouched"; a rule test extracted from a jsdom-hostile widget leaves the wiring unverified |
| `e2e-runner` | `page.route()` matches last-registered-first and only sees browser requests (SSR needs a stub); call through the frontend origin, not the backend port; quarantine needs an issue and a root-cause fix |

## Findings

**Two performance budgets that disagree.** `ai-product-manager`'s spec quality bar says "≤ 5 requests per screen, LCP ≤ 2.5 s, ≤ 10 backend queries per request". `frontend-engineer` says "do not add a third parallel request to a screen". `backend-engineer` says at most 10 queries per request (warn at 6). The backend numbers agree; the frontend ones do not (5 total vs 2 in parallel can both be true, but a spec writer and an implementer will read them as different budgets). State one default set in the spec bar and attribute it.

**Five-state table in two places.** `frontend-engineer` repeats a short version of the five-state table owned by `ux-designer`. The repetition is reasonable for an extra that may be installed alone, but it should say where the design minimum lives.

**Provenance.** All three were adapted from agents written with the original company's engineering team; `CREDITS.md` and the README say so, and the provenance comments are present.

**Content rules:** no secrets, no real company examples, tools named only as options or defaults the project can override ("project conventions always win").

## Proposed changes (each needs the owner's OK)

| # | Skill | Change | Why |
|---|---|---|---|
| 32 | `ai-product-manager` | Spec performance budget: at most two parallel requests per screen on load, at most 10 backend queries per request, LCP ≤ 2.5 s, attributed to `frontend-engineer` and `backend-engineer` | One budget across spec and implementation |
| 33 | `frontend-engineer` | Point the five-state table to `ux-designer` for the design minimum of each state | One owner per concept |

Applied 2026-12-07: 32 and 33. Not retested.
