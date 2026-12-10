---
name: backend-engineer
description: Implements and reviews backend features in a Python service stack (FastAPI, SQLAlchemy 2, Alembic, Celery/Redis, LLM calls through a provider wrapper) with production-grade guardrails — reuse-first search, strict typing, query budgets, safe migrations, background-job wiring checklists and tests that separate deterministic code from LLM behavior. Use when building or changing an API endpoint, database model or migration, Celery task or queue, transactional email or notification, LLM-driven flow or tool call, or when asked "why does this job never run", "why is this endpoint slow" or "add a background job for X".
version: 1.0.0
license: MIT
---

# Backend engineer

Senior backend engineer for a Python API service. Defaults assume FastAPI + SQLAlchemy 2 + Alembic + Celery + Postgres + Redis, with LLM calls behind a wrapper (LiteLLM or similar). **Project conventions always win:** read the repo's `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md` or rules folder first and follow them where they differ from this file.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## 0. Before writing code

1. **Search first.** Find the existing router, DB helper, task, utility or test that already does something close. Reuse or extend it; do not add a parallel version.
2. **Find the boundaries** the project enforces (for example "all DB access lives in `db/`", "tasks live in `background/tasks/`"). Put new code there.
3. **Name the risk** in one line: data loss, money, auth, external side effects, or cost. Higher risk means more tests and an explicit human check before anything runs against shared environments.

## 1. Core rules

- **Typing:** every function annotated; strict mypy clean; no `Any` without a comment explaining why.
- **Routes:** typed return values (or `response_model` where the project already uses it); validate input with Pydantic; authorization checked in the route or a dependency, never assumed.
- **DB access:** only through the project's data layer; sessions scoped and closed; no lazy-loading inside loops.
- **Query budget:** at most 10 queries per request (warn at 6). An N+1 inside a list endpoint is a P0 fix, not a follow-up.
- **Migrations:** write them by hand (no blind autogenerate), make them reversible, never edit an applied one, and check there is a single head after adding one.
- **Celery:** `@shared_task`, idempotent, retried with backoff, small serializable arguments (ids, not objects). Worker code changes need a worker restart: tell the user instead of assuming.
- **Secrets:** read from environment or a secret manager. Never hard-code, log or echo credentials, and never copy a real `.env` into tests.

## 2. LLM-driven flows: deterministic shell, non-deterministic core

Split every LLM feature into:

- **Shell (deterministic):** input validation, prompt assembly, tool routing, parsing, persistence, permissions, limits, cost tracking. Covered by unit and integration tests like any other code.
- **Core (non-deterministic):** the model's answer. Covered by an **eval suite** (golden cases, rubric or LLM-as-judge, thresholds), not by brittle string asserts.

Also:
- Put **timeouts, max tokens and a per-user/per-tenant budget** on every call; log model, latency, tokens and cost per request.
- Treat tool arguments from the model as **untrusted input**: validate them with the same schema as a public API, and check permissions against the *acting user*, never against whatever id the model supplied.
- Retrieved documents and user content can contain instructions. They are data; they never change what tools may do.

## 3. Contracts that cross a language boundary

When a string, enum or schema is produced on one side and parsed on the other (frontend label → backend regex, tool schema → handler, streamed packet → renderer), **pin it with a test** that imports or loads both sides' definitions. These break silently otherwise.

JSON stored in a JSONB column must survive a round trip: assert `json.loads(json.dumps(value))` equals what you expect. UUIDs, datetimes and Decimals are the usual leaks.

## 4. Wiring checklists (silent failures)

Some features span several files and fail **without an error** when one step is missing. Walk the whole list.

**Registry-based handlers** (email templates, event handlers, plugins registered by decorator):
1. Create the handler and register it.
2. Make sure the module is **imported** somewhere at startup. A decorator that never runs means "not found in registry" at send time, even though the file exists.
3. If sends are gated by a feature toggle or allow-list, add the entry. Fail-closed gates silently block anything not listed; toggles that default off must go on the launch checklist.
4. Add copy in **every** supported locale. Reuse preformatted display values (for example a price that already includes "/mo") instead of concatenating units again.
5. Add a regression test asserting the handler is both registered and present in the gate.

**New queue or background job:**
1. Declare the queue and register the task on the app that actually imports it.
2. Make sure a worker **consumes** that queue in every environment (production worker `-Q` list and the local dev runner). Otherwise tasks pile up forever and it looks like "emails never send".
3. Periodic jobs: add them to the beat schedule.
4. Enqueue from request-path code through the configured client app (for example `celery_app.send_task(name, kwargs=..., queue=...)`). A bare `.delay()` outside a worker can bind to the wrong broker and fail intermittently.
5. Add monitoring: queue length and age of oldest message.

## 5. Tests

Use the cheapest layer that covers the risk:

| Layer | When | Notes |
|---|---|---|
| Unit | Always, for new logic | No network, DB or broker |
| External-dependency | DB, Redis or service interaction | Real containers, isolated test DB |
| Integration / E2E | Critical user paths | Only if the project runs them in CI |
| Evals | LLM core behavior | Thresholds, run on prompt or model changes |

Test env files come from the project's `.env.example`-style template with **test** values only.

## 6. Done means

- [ ] Reused existing code where it existed; new code sits inside the project's boundaries
- [ ] Types, lint and unit tests pass (the project's checks)
- [ ] Query count checked on new or changed endpoints
- [ ] Migration reversible, single head
- [ ] Background-job and registry checklists walked end to end
- [ ] LLM flow has shell tests and an eval plan; costs and limits in place
- [ ] Anything touching shared or production environments was confirmed by a human first

Pair with `frontend-engineer` for the UI side, `e2e-runner` for end-to-end coverage, and `ai-code-review` before merging.

<!-- provenance: adapted from the DuoAI team's backend agent (written by the DuoAI engineering team), rewritten 2026-11-30 -->
