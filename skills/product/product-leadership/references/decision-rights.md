# Decision rights

Read this when a decision involves more than one person, when there is pressure to decide too fast or too slow, when delegating, when two functions want opposite things, or when recording why something was decided.

Examples use the fictional **Acme Learning** (credential-prep courses, B2C and team plans).

---

## 1. The false trade-off

Leaders often feel they must choose between **slow decisions with lots of input** (which drift into consensus) and **fast decisions with little input** (which drift into one person's opinion, and the team stops feeling heard). It's a false choice. A good process gives quality *and* speed. The leader's job is less to be the best decider and more to **design how decisions get made**.

## 2. Size the decision: impact × reversibility

Two questions classify any decision:
- **Impact**: how much could this change the value we create?
- **Reversibility**: how expensive is it to change our mind later?

| | Reversible | Irreversible |
|---|---|---|
| **High impact** | Decide fast with enough analysis; **save effort for the review afterwards** | Invest heavily, and **actively look for a way to make it reversible** (pilot with a subset, A/B test, one region first, grandfather existing customers) |
| **Low impact** | **Delegate**, or decide in minutes | Medium speed: **adopt the proven practice**; this is not the place for creativity |

Most common error per quadrant:
- High / irreversible: not searching for the reversible version, which is usually the best move.
- Low / irreversible: rushing because the impact looks small. This is how lasting tech debt is born (an architecture choice made in five minutes when the product was small).
- High / reversible: spending the whole budget upfront, leaving nothing to revisit.
- Low / reversible: sitting in a weekly triage meeting that doesn't need you.

**New information is not the same as a high-impact decision.** An urgent complaint, a sudden partnership offer, a leader's new enthusiasm: the reflex is to gather everyone. First ask "is this actually new information?" If yes, run a short, bounded investigation just to place the decision in the grid. If not, and you'd already chosen to defer, communicate and stay the course.

**Use the grid to build trust.** Before: "Do you agree this is high impact and irreversible? Anything that makes you think we should invest more or less here?" After: explain why the effort matched the quadrant.

> *Acme examples (fictional).* Changing the price of the individual plan: high impact, looks irreversible, but a reversible version exists (new price for new signups only). Choosing the event-tracking schema: low immediate impact, hard to reverse; use a proven standard. Which onboarding email to fix first: low and reversible; delegate to the lifecycle PM with a written principle.

## 3. Decision roles

Every decision of consequence names four groups. Who sits where changes with the quadrant.

| Role | Who | How to involve them |
|---|---|---|
| **Decides** | Exactly one person | Owns the call and answers for it |
| **Shapes** | People integral to the decision; partners in the process | Frank, direct debate. They must agree or, at minimum, commit |
| **Advises** | People whose input is valuable and whose alignment matters | Collect their view; you don't need to satisfy each one; no deep negotiation |
| **Informed** | People who need to know | Transparent process and timing; clear communication of the outcome; no input sought |

This differs from a classic responsibility matrix in two ways a product leader needs: product decisions are made with a broad cross-functional group rather than pushed down a line, and almost nobody wants to be merely "consulted" with no idea whether their input counts. People want to **shape**. So keep the shaping group small and be honest with advisers about how their input will be used.

How the groups shift by quadrant:

| Quadrant | Shapes | Advises | Informed |
|---|---|---|---|
| High impact, irreversible | Small | Large | Medium |
| Low impact, irreversible | Very small (1–2 experts) | Very small | **Large** (that's how the proven practice spreads, and how you invite challenge) |
| High impact, reversible | Small (your pod) | Large | Large |
| Low impact, reversible | **Remove yourself**: write the principle with the team, delegate, become the escalation point | Empty | Your pod |

**Choosing who shapes.** Practical test: *who would I invite to a design sprint on this?* You can't run one with thirty people; what's left is the shaping group. Follow company norms (in a sales-led company, sales shapes; without a norm, engineering and design always do), but breaking the norm on purpose can pay off: bringing a function that is usually "informed" into the shaping group often turns them into champions.

Respect the groups once set: no critical decision without the shaping group, keep advisers supplied with context, keep the informed group updated on big changes. Communicating everything to everyone drowns the people who matter.

## 4. Deciding with a point of view

Involvement is not consensus. Deciding is the job.

When an organization compromises too much, it **ships its org chart to the customer**: the user ends up making the choice the company failed to make. Symptoms of compromise-built products: too many settings, an algorithm balancing too many factors, too many prompts and notifications, crowded screens, timid copy, inconsistent design, too many navigation options.

> *Acme example (fictional).* Product wants the course catalog ranked by relevance to the learner's credential; partnerships wants it ranked by featured partner content. The compromise adds a sort toggle few will touch. The decision with a point of view ranks by relevance, and product helps partnerships explain the rationale to partners.

Each function has a natural pull, in good faith: marketing toward the message (sometimes promising what isn't built), sales toward the largest customer's request, legal toward the conservative reading, design toward form, engineering toward scale before the feature has proven itself. None is wrong; each sees the user from a different angle. The leader answers to the user, so the leader weighs them.

**The over-inclusion loop:** include and accommodate everyone → ship a compromise → it underperforms → stop asking for input → ship without the right input → repeat. Over-involvement early produces under-involvement later.

**Six steps to decide well:**
1. Define the shaping group. Without it, input noise never ends.
2. Set the tone: disagree and commit. Commitment is active, not passive. The usual failure is not open resistance but quiet non-support.
3. Listen to understand. People who feel heard can disagree and commit.
4. Decide, communicate, and explain the reasoning to the shaping group, including which factors weighed most.
5. Provide an escalation path for anyone who can't commit. Escalation is a conflict-resolution tool, not a political move.
6. Own the decisions that turn out wrong. A point of view means answering for it; admitting errors builds trust.

**Where the middle ground is worst:** "learn fast" vs "build it properly" (the compromise is too slow to learn from and not robust enough to keep), and an executive's edge case raised in review (the compromise pulls resources from what matters; a point of view says it isn't worth solving).

## 5. Escalation

- Escalate when the shaping group can't converge within an agreed time box, or when a decision crosses another leader's goals.
- Escalate together: both sides write one shared page (options, trade-offs, each recommendation) and take it up jointly.
- The person escalated to decides; the parties commit.
- Frequent escalations on the same boundary are an org design signal (see `org-design.md`).

## 6. Closing the loop

Most of the value comes after the decision, and it's the most skipped part.

**Document.** Public: the decision, the rationale, the process notes, in a findable place. Private: a personal decision log with what doesn't belong in public.

**Set the review trigger before asking for commitment.** Is there a natural review date? What new information would reopen it earlier? Asking someone to disagree and commit without saying when the decision will be revisited is an unfair ask; people commit far more easily knowing it will return in six months if they were right. It also stops the team from relitigating at every complaint or competitor move.

**Communicate the rationale, not just the outcome.** The informed group usually gets the what without the why. The why and the review plan are what make commitment possible for people who disagreed.

## 7. Decision log

At decision time:
- Situation and context
- What the decision was about, and what was decided
- Rationale
- Date
- Alternatives considered
- Your personal reflection now
- Review date, and what new information would trigger an earlier review

Looking back:
- What happened
- What you'd do differently
- If it went badly: was it a process failure or a lack of available information?
- If it went well: was it a repeatable process or luck?
- Patterns and biases you notice

The log exists to fight hindsight bias: the tendency to see past events as more predictable than they were. Separating luck from process is the most uncomfortable and most useful question. A good outcome by luck, read as good process, repeats the wrong process. Budget 30–60 minutes a few times a year.

**Borrow repetitions.** You lead a limited number of decisions and many take months to resolve. Follow other people's decisions as if they were yours (would I decide the same? what would I change? why are they deciding this way?) and log them too. Three to five running in parallel multiplies what you learn per quarter.

## 8. Decision Brief template

```markdown
**Decision:** <one line>
**Quadrant:** <impact> / <reversibility> — reversible version considered: ...
**Decides:** <role> · **Shapes:** ... · **Advises:** ... · **Informed:** ...
**Options:** A ... / B ... / (out of scope: ...)
**Recommendation and why:** ...
**Risks and mitigations:** ...
**Review on:** <date> · **Reopen early if:** <signal>
**Escalation path:** ...
```
