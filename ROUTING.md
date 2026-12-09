# Make routing automatic

Skills are chosen by their descriptions, and broad questions ("how engaged are our users?") often get answered without one. Text in your project's `CLAUDE.md` (or `AGENTS.md`) is loaded on every turn, so a short note there sends product work through the router and keeps the conventions that matter most in front of the agent.

**In Claude Code you do not need to paste anything.** The `pipelines` plugin (which holds `product-router`) adds this block to the context at the start of every session and again after `/clear` or a compaction, through a `SessionStart` hook that only prints this text (`pipelines/hooks/hooks.json`). To turn it off, set `PRODUCT_SKILLS_ROUTING=off` in your environment.

Paste the block yourself into your project's `CLAUDE.md` (or `AGENTS.md`) when you use another agent, do not install the `pipelines` plugin, or turned the hook off:

```markdown
## Product work (product-skills)

- For product, research, design, growth, analytics, pricing, go-to-market or AI-eval work,
  start with the `pipelines:product-router` skill: it picks the right skill and runs it.
  Do not answer from general knowledge first.
- Multi-step work (launch, price change, idea to merged PR): use the matching `/pipelines:<command>`.

Conventions that always apply:
- Every rate states numerator, denominator and window. Tier or segment shares use the users
  active in the window as the denominator; report inactive users as a separate line.
- Day N retention says whether it is N-day or unbounded, calendar day or 24 hours, and
  excludes cohorts too young to have reached day N.
- Every number carries its source or is labelled as an assumption; mark gaps [NEEDS EVIDENCE].
- Prioritize with impact × confidence ÷ effort, each 1–5.
- Stop for human approval before anything is published, sent, spent, deployed, or a price changes.
```

**What this changes, and what it does not.** The note helps the right skill get *invoked*; it does not change what a skill does once invoked. The conventions in the block are content too, always loaded, so if you measure the effect, compare four arms: no plugin, plugin only, plugin plus this note, and explicit invocation by name (see `docs/evals/BENCHMARK-METHODOLOGY.md` §9). Untested so far.
