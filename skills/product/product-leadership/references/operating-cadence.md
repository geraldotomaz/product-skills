# Operating cadence

Read this when setting up planning and review rituals, when a team is slipping, or when deciding whether (and how) to step in deeply.

Examples use the fictional **Acme Learning**.

---

## 1. Why alignment compounds

Think of each person as a vector with a magnitude (individual impact) and a direction. Pointed the same way, efforts add up. Slightly off, they partly cancel. The usual failure isn't open conflict; it's a whole team pushing hard in slightly different directions, each sure they are giving everything, with the total below the sum of the parts.

The cost stays invisible until late. When several functions ship many changes at once and a key metric drops, nobody can tell which change caused it, and it can take months of experiments to find out. Alignment also snowballs: aligned high performers keep others aligned.

Goals are worth only as much as they influence day-to-day work. The wrong fix is "let's add a weekly sync for this" until calendars fill with low-value meetings. Four variables trade off: **frequency, audience, format, content**. Large audiences need low frequency; dense content needs async.

## 2. Planning cycle

| Cadence | What happens | Detail |
|---|---|---|
| Yearly | Strategy review; org design and talent plan follow | `product-strategy`, `org-design.md` |
| Quarterly | Roadmap → goals → post-mortem → socialize up then across | `roadmaps-and-okrs.md` §6 |
| Monthly | Learning review across owners | §4 below |
| Weekly | Async status on commitments | §3 below |

## 3. Weekly: async status

Async, read by most of the company (which forces brevity), standardized. Standardization only works if goals are standardized; if each team writes goals differently, nobody can read the reports.

Per commitment, three fields:

1. **Progress %.** Often a subjective estimate, and that's fine. Progress can go **down**: dropping from 40% to 30% after discovering more scope is correct; holding at 40% blurs the signal.
2. **Confidence of finishing this quarter.** Blue = done · Green = high · Yellow = uncertain · Red = won't land in time.
   - **Green straight to red is the most important signal in the report**: the team was surprised or its read was off. Expect at least one week of yellow first. Watch for "green for 10 of 12 weeks, red for the last two".
   - Make red acceptable. Punishing red teaches teams to hide bad news and paint things green. Put the reds on the table every week and point the best thinking at them.
3. **Discussion.** Not a checklist of finished tasks. Only what's new or still open: change of direction, blocker, dependency, people issue, time-sensitive information.

Reading the series across the quarter, look for: no progress, wild swings in confidence, and sudden jumps.

```markdown
| Commitment | Owner | Progress | Confidence | Note (new/open only) |
|---|---|---|---|---|
| 30-day retention of credential-seekers 40% → 46% | Learner team | 35% (was 40%) | Yellow | Readiness score scope larger than planned; cutting the mobile version |
```

## 4. Monthly: learning review

Monthly because detailed conversations more often turn reactive, chasing noise. Audience: every owner of a commitment (the PM and equally accountable peers from other functions; at minimum each team's leads). Live, so teams hear each other.

If the weekly works, the monthly is **not about status; it's about learning.**

| Weak | Strong |
|---|---|
| "We had 5 commitments, closed 2, next month we take the next 2." | "We worked on 3 of 5. Interviews showed #1 rests on a wrong assumption about what learners want. So we're dropping #4 and doubling down on #2 and #3." |

Agenda in thirds: learnings of the month (test results, tangible evidence) · progress and confidence, going deeper on what the weekly flagged · priority changes, including commitment changes to raise with leadership before they become official.

Is it working? Are we bringing applicable learning? Is the team intellectually honest or performing? Does everyone contribute? Do we leave with a revised plan when new information appears? Are we spotting what needs to go to leadership, especially unreachable commitments or ones leading to a bad customer outcome? Good monthlies have continuity: each picks up where the last left off.

## 5. Quarterly: business review

Audience: executives and senior leaders. Format: a prepared read (memo or deck), not team-by-team presentations. Purpose: manage up, aligning leadership's understanding of goals and progress.

The near-universal mistake: using it as a retrospective of what the team did. Spend almost no time (under 10%) on what you did and nearly all of it on what you learned and what it means.

Cover: status of last quarter's goals (what was and wasn't met) · learnings and how goals evolved during the quarter · next quarter's goals. Typical split: about a third on results and learning, two thirds on the new goals, with explicit time to check them against company strategy.

The best leadership feedback answers **how** and **why**, not **what** and **when**. Get it by sending a pre-read that already settles the what and when. Strong teams treat the review as a trust-building tool, not an exam. For the exec and board angle, see `executive-influence.md`.

## 6. Selective deep involvement

The irony: the leader most determined not to micromanage often ends up micromanaging the most, because they don't step in early, don't develop the team, and then must rescue the quarter.

| | Team autonomous | Team not autonomous |
|---|---|---|
| **Leader in control** | Scalable leadership: the leader trusts the work, the team feels empowered. The goal | Deep involvement: the leader takes control and gets prescriptive |
| **Leader not in control** | Hands-off: the team runs free and outcomes don't show up | — |

Between hands-off and deep involvement, deep involvement is the right choice. The problem is **staying there**, which burns the leader out and produces worse product and a frustrated team.

Three properties separate selective involvement from mismanagement:

1. **Warranted.** Only when an urgent business outcome is at risk, signaled by: a PM not progressing despite active coaching, or a PM unable to produce a roadmap that looks high-priority and high-impact. In short: the report has neither earned credibility nor a path forward that inspires confidence. Stepping in every time the work is below *your* bar means you'll do it forever and the team never grows.
2. **Temporary.** The point of stepping in is to stop stepping in: show the way and close the gap. If autonomy isn't regained, it's a performance case (`developing-people.md` §5), not permanent oversight.
3. **Productive, with a plan.** Useful moves: change the tasks (prescriptive at task level), add resources, make the critical calls so ICs can execute, co-create live with real-time coaching, broker alignment with peers and executives, fill information gaps with strategic context. Ideally both sides can judge whether the plan worked.

Communicate in four steps: **why** (which outcome is at risk and why it's urgent enough) · **what** (your actions and what you expect from the team) · **when** (how long, and the plan to hand back) · **questions** (so people leave in disagree-and-commit rather than quiet resentment).

What good looks like: a launch lands far below its revenue commitment; leadership joins a short, structured daily check-in with fresh metrics, room to test reasoning, decide and allocate resources, which removes the lag between finding information and getting approval. Once the number recovers, a dedicated team takes over and leaders step out. What bad looks like: quarterly-review-level scrutiny every two weeks, so preparation eats the real work, good ideas get shot down on the spot, and the best people leave.

```markdown
## Intervention plan: <team / goal>
**Why:** <outcome at risk, why urgent>
**What I'll do:** <tasks / resources / decisions / co-creation / alignment / context>
**What I expect from the team:** ...
**Until:** <date or condition> · **Handback plan:** ...
**How we'll know it worked:** ...
```
