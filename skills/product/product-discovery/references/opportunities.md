# From evidence to opportunities

Read this for Step 2 and Step 3: where evidence comes from, how to write an
opportunity, how to arrange the tree and how to compare.

## 1. Sources, and what each is good for

| Source | Good for | Watch out for |
|---|---|---|
| Usage data | What people actually do, how often, where they drop | Shows *what*, rarely *why*; only covers people already in the product |
| Support tickets, chat logs | Pains severe enough to write about | Skews to people who complain; new users underrepresented |
| Sales and success notes, lost-deal reasons | Buying blockers, missing capabilities | Salespeople summarise in feature terms; ask for the customer's words |
| Interviews about past behavior (`ux-research`) | Why, context, workarounds, what they tried | Small n; leading questions produce agreement |
| Surveys | How widespread a known problem is | Bad at discovering new problems; stated preference |
| Public posts and reviews (`market-mining`) | Pains of people who are not customers yet, competitor gaps | Loud minority; selection bias |
| Feature requests | Signal that a problem exists | The requested solution is one guess among many |

Count requests by **distinct customer**, not by mention, and keep the date:
ten requests from one account in one week are one data point. A request log
that only remembers the last loud request overweights recency.

## 2. Evidence atoms

One atom = one observation. Fields: what was said or done (quote it), who
(segment, not name), source, date, n. Strip personal data before atoms leave
the source system.

Good: "Learner, commuter segment, interview 2026-11-04: 'I start a lesson on the
train and never finish it before my stop.'" (fictional)
Bad: "Users want shorter lessons." (a conclusion with no source)

## 3. Writing an opportunity

- From the customer's side, in their words where possible.
- No solution inside it: "I lose my place when I switch devices", not "add
  cross-device sync".
- One problem per statement. "Lessons are long and boring" is two.
- Specific enough to test, broad enough to allow several solutions.

Test: if you can only think of one way to solve it, it is probably a solution
in disguise. Rewrite one level up.

## 4. The tree

```
Outcome: more adult learners still studying in week 4
├── I can't find time to study on busy days
│   ├── Lessons don't fit the gaps I have (10 min on a commute)
│   └── I forget until the day is over
├── I don't know what to study next
└── I lose motivation once I fall behind
    └── Catching up feels impossible after missing a week
```

(Fictional.) Broad opportunities at the top, narrower ones beneath. Compare
siblings with each other, not a leaf with a branch. Solutions hang under the
leaf they address; one solution can serve two leaves, which is a point in its
favour.

## 5. Sizing

For each opportunity, fill what you can and label the rest as estimates:

- **Reach:** people in the target segment who hit it per month. From data
  (people who abandon a lesson mid-way), or from research share × segment
  size, labelled as an estimate with a range.
- **Severity:** what it costs them now. Time lost, money, risk, or giving up
  entirely. Giving up is the strongest signal.
- **Workaround:** what they do today. A spreadsheet, a competitor, a manual
  process, or nothing. Paid or effortful workarounds mean real demand;
  "nothing" often means a tolerated annoyance.
- **Outcome link:** a range, not a point. "If half the people who abandon
  lessons on the commute finished one more per week, week-4 activity might rise
  1–3 points" (fictional), with the assumptions stated.
- **Confidence:** high (behavior in data, several sources), medium (consistent
  interviews or tickets), low (one source, stated preference, one loud voice).

## 6. Choosing

Keep the factors in separate columns and write the rule beside the table.
Useful rules:

- Largest reach × severity inside the target segment, among those with at
  least medium confidence.
- When confidence is low everywhere: the opportunity where one cheap test
  would settle the most.
- An opportunity that unblocks others (fixing it makes the next ones
  reachable) can go first even if smaller.

Write the **not now** list with the reason ("low reach outside the target
segment", "needs data we do not collect yet"). It prevents the same debate
next month.

Avoid: one weighted score (the weights decide the answer and nobody chose them
on purpose); voting (it measures how persuasive the proposer was); building
the most requested feature without asking which problem the requests share.
