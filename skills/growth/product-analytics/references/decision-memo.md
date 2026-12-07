# Decision memos, confidence levels and charts

## 0. Insight or not (fictional example)

> Not an insight: "38% of learners use flashcards."
> Insight: "Learners who finish a flashcard deck in week 1 are 2.1× as likely
> to be active in week 8 (n = 4,200, 95% CI 1.8–2.4); the reverse direction is
> not ruled out, so we propose a test that prompts decks in onboarding."

## 1. Decision memo template

Lead with the conclusion. Method and corrections go at the end. For narrative
craft, see `strategic-storytelling`.

```
Title: [the conclusion, as a sentence]

Decision requested: [what, by whom, by when]

Bottom line (2–3 sentences):
[Finding in present tense, with the size of the effect on the whole base.]

Confidence: High / Medium / Low — [one line on why]

Situation:     minimal context, the goal, and evidence that the goal matters
Complication:  what stands in the way, with the size of each barrier
Question:      what must be decided
Answer:        the proposal, with expected impact of each part

What this data cannot tell us:
- [limitations: missing surfaces, immature cohorts, correlation only, etc.]

Options considered:
| Option | Expected impact | Cost / effort | Risk | Recommendation |

Next steps and owners:

Method note:
- Metric specs (numerator, denominator, window, filters, source)
- Period, n, data freshness at time of query
- Checks run (join sanity, duplicates, series breaks)
- Corrections log: | Claim | Earlier value | Current value | Why it changed |
```

Size every barrier: without sizes, leadership cannot choose between them. Avoid
the two classic failures: **ignoring the elephant** (solving the small barrier
and skipping the big one) and the **long shot** (one expensive, unlikely fix
for the big barrier while five medium fixes would add up to the same).

## 2. Confidence levels

| Level | Use when | Typical evidence |
|---|---|---|
| **High** | You would bet a significant decision on it | Randomized test or a strong natural experiment; consistent across two sources and two windows; mechanism understood |
| **Medium** | Directionally right, size uncertain | Consistent observational pattern across cuts; plausible mechanism; known confounders controlled but not all |
| **Low** | Worth a test, not a decision | One cut, one source, small n, or unresolved data-quality questions |

Calibrate evidence to the expected resistance: a finding that confirms what the
room believes needs little; one that contradicts it needs a lot, plus answers to
the objections before they are raised. Sending a loose number early to
leadership costs more than one more day of checking.

## 3. Formats

| Format | Purpose |
|---|---|
| Strategic recommendation | Win a decision (use the memo above) |
| Discovery update | What we are learning, including "we don't know yet" |
| Delivery update | What is being built and what is blocked |
| Impact review | What a shipped solution delivered against its scorecard |
| Recurring metric update | One metric on a schedule, with a reading |

**Recurring update rules:** cover closed periods only; include a one-line
reading that changes each time (if nothing happened, say the period was normal
and compare with the previous one); footer with the source of each number; never
skip silently: publish what you have and state what is missing. Automating
delivery (a scheduled send from the BI tool) needs human approval.

## 4. Audience

Tie the number to what the audience is measured on: the leader's scorecard for
leadership, the team's metric for engineering and design.

## 5. Charts and tables

Every chart has: the **conclusion as its title** (not a description), labeled
axes, an **annotation** at the point that matters, and a footer with n, window,
filters and source.

Tables: round sensibly, sort by size, add relative columns (share of total,
median), and use separators to group rows. Line charts with more than three
crossing series become bar charts or small multiples.

The ten-second test: someone glancing at it understands the point. If not, fix
the chart.

## 6. After publishing

- Find other documents, decks, cards and skill files that cite a number you
  corrected, and update them or list them for the owner.
- Prefer extending an existing document over creating a new one; the value is
  often in the connection.
- If a question will recur, propose a saved card with the metric spec in its
  description (create it only after approval).
