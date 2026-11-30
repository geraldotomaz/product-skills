# Developing product managers

Read this when assessing a PM, giving or asking for feedback, writing a development plan, handling underperformance, or deciding where to spend your own time as a leader.

People decisions (performance plans, exits, promotions) stay with the human leader and their HR partner. This module helps structure and draft; it never decides. Refer to people by role in anything that may be shared.

---

## 1. Feedback that compounds

The traditional process (a review once or twice a year, generic questions, one rating) serves the company's promotion and exit decisions and does little to develop PMs:

1. It judges product outcomes, not root causes. Two PMs miss the same goal: one couldn't get engineering to prioritize (stakeholder management), the other was handed a badly set goal (a leadership problem, not theirs).
2. It collapses everything into one number the PM can't act on.
3. It confines feedback to the ritual; feedback on a weak presentation three months later arrives after the cause is forgotten.

| Weak feedback | What happens | Strong feedback |
|---|---|---|
| Too high-level ("be more strategic") | PM doesn't understand, does what they already do, gets the same note next cycle | Names the root cause and the specific capability |
| Subjective, anchored on one episode | Easy to dismiss | Anchored on an objective standard the team knows |
| Stale | "If it mattered they'd have said so" | Continuous: real time and at check-ins |
| Over-hedged ("not a big deal") | The message dissolves | Direct and caring at once |
| Wrong setting (in front of peers, or when overloaded) | Feels like criticism for its own sake | Both sides opted into a feedback system |

**Ask "why" until you can act.** Same outcome, opposite root causes:

> *Acme example (fictional).* Two PMs both missed "raise practice-test completion by 15%".

| | PM A | PM B |
|---|---|---|
| Outcome | Missed the goal | Missed the goal |
| Why? | The adaptive-review feature slipped a quarter | The adaptive-review feature shipped but was rolled back |
| Why? | Design and engineering learned about it late | Early cohorts completed more tests but scored worse on readiness |
| Root | Didn't bring partners in when setting the goal → stakeholder management | Chose learner outcomes over the metric, and documented why → sound judgment; the goal itself was set on the wrong metric |

PM B shows strong performance with a weak outcome. Stopping at the first "why" rates both the same. Apply the same chain to vague impressions ("needs to communicate better") until it reaches a specific, coachable situation.

**The loop:** assess against a capability model → deliver the review → co-create the plan → execute with regular feedback → repeat. It costs leverage in the short term, which is why most leaders postpone it.

## 2. Capability model

Use a shared model so feedback is concrete. A workable set of twelve capabilities in four areas (adapt to your company's ladder if one exists):

| Area | Capabilities |
|---|---|
| Execution | Specifying work · Shipping · Product quality |
| Customer insight | Data fluency · Customer understanding · Experience design |
| Strategy | Owning business outcomes · Vision and roadmap · Strategic impact |
| Influence | Stakeholder management · Team leadership · Managing up |

Don't ask whether a capability applies; ask how it shows up in this kind of work (an internal-tools PM's customers are internal stakeholders; an API PM's experience design is the API's shape).

**Four ratings**

| Rating | Meaning | Rule |
|---|---|---|
| Exceeds | Above expectation for the level | At most ~3; five means the filter failed |
| On track | Meets the level | Most strong performers sit here |
| Focus now | Below, and it's what is holding them back now | 2–3, never the whole list |
| Not a focus yet | Below, but can wait a cycle or two | The bucket traditional systems lack |

People with real spikes in a few capabilities tend to drive the most growth, even with gaps elsewhere. With strong performers, sharpen the spike rather than sanding every edge.

Fitting into an existing HR process: if it's open-ended, use the model to structure answers; if it's values-based, layer the model on top; if there's already a PM rubric, use the rubric and keep the model for your own thinking. Adjust for culture (the same capability means different behaviors in a research-heavy vs an analytics-heavy company) and for seniority (juniors live on execution; seniors on strategy and outcomes). Calibrate with other managers **before** telling a PM where they fall short of a promotion bar.

## 3. Running a review

**Inputs**
- Execution: goal history, specs, analyses, status reports, how they handled critical meetings. (If these artifacts don't exist, the execution process needs work.)
- Feedback: **self-review** (structured by the capability model plus the "why" chain on their own cycle; the most valuable and most misused input), 1–2 targeted peer questions per close partner ("is this PM an effective partner for getting product shipped?"), past reviews (did my previous feedback make any difference? If not: unclear, not actionable, wrong, unmotivating, or tried and stuck?).
- Management (for people leaders): their team's performance and hiring record.

Biggest value: where the self-review and your view diverge.

**Separate PM performance from product outcome**

| | Weak outcome | Strong outcome |
|---|---|---|
| Strong PM | Good person on low-value work: fix the scope | Flying |
| Weak PM | Not taking off | Riding on a good team, boss or product |

Rating on outcome alone mistakes the rider for a star (promote them and they struggle, and the people who knew leave) and the misallocated strong PM for a problem.

**Write** about the exceeds, the focus-now items, and where your view differs from theirs. Pair the spike with the gap, in that order.

**Plan** has three parts (four for people leaders): strengths to use more, 2–3 development areas with concrete steps, **path to promotion** (almost every PM asks; almost no leader answers honestly; saying "you need to show X over 12–18 months" beats silence), and how they'll manage their own team's performance.

**Meeting**: send the written review 1–3 hours before. Then: build trust and invite disagreement (5–10 min) → walk through what matters, **rating last** (15–20) → questions and disagreement (15–20) → co-create the plan (15–20) → close with mutual commitments and the follow-up rhythm (3–5). The PM picks the 1–2 strengths and 1–2 areas; you offer ideas after. A plan they own beats a better plan they don't. Steps are education, relationships or projects that serve the team and grow the person, in 30-day windows.

**Execute**: check-ins booked right after the review, never more than 30 days apart, with the PM running a living plan doc; plus real-time feedback as a habit, including telling them when the fix worked.

## 4. Where the leader spends time

Leverage = impact ÷ leader time. Given the same brief ("grow revenue next quarter"):

| Tier | What happens | If I did their work, I'd change… |
|---|---|---|
| Multiplier | Runs with it; returns with results, learnings and unrequested ideas | Nothing |
| Reliable | Returns with a prioritized list; executes once priority is set | Only the polish |
| Needs shaping | Needs help prioritizing, delivering and reading results | The fundamentals |
| Net drain | Needs help even with the list; half the projects don't ship | Almost everything |

Below "needs shaping", each hour invested returns less than an hour of work. Temporary dips are normal (onboarding, new role, new team), and junior PMs need more time by nature.

**Why time drains downward:** the struggling PM asks; the strong PM doesn't, so their 1:1 gets cancelled. Two reasons this is expensive: moving a reliable PM to multiplier costs about as much as moving a drain to needs-shaping, and yields far more (outcome capacity vs output capacity); and uncoached strong PMs plateau, and fast climbers plateau soonest, then disengage or leave.

**Boost strong performers:** protect and upgrade their time (talk outcomes, support and coaching, not project details) · pave the stretches that need authority they don't have (an approval, a stakeholder dispute, an extra engineer, context from two levels up) · coach: compounding feedback, strategic context, sponsorship (understand what success means to them, including goals beyond this company), and energy management · plug them into high-value opportunities instead of boxing them in to protect current work.

## 5. Underperformance: diagnose before acting

Leaders delay because the decision is hard, diagnosis feels laborious, or they're too far from the work. The feedback loop above solves all three. Acting fast means diagnosing fast, not exiting fast.

| Driver | How to spot it | Response |
|---|---|---|
| Disengagement | A pattern (not an episode) of missed deadlines, absence, indifference to feedback | Behavioral plan: concrete examples and impact, candor about severity; motivation is the PM's responsibility, the leader removes blockers |
| Toxic but delivering | Does the team want to work with this person? Rule out misunderstanding first | Act immediately. "Business-critical" is the standard excuse; tolerating it signals it's acceptable |
| Opportunity mismatch | Did they have a real chance (resources, support, stable priorities)? | Close the opportunity gap first; informal plan, not a formal one |
| Capability mismatch | Assess against the capability model: strong in the wrong capabilities, suited to a different type of product work, or not suited to the PM role | Capability plan: explicit, directive steps and measurable expectations |

A plan that works is specific to the root cause, time-boxed (30–60 days is common), measurable ("communicate better with engineering" is not an expectation; "deliver an implementation plan approved by the engineering lead by quarter end" is), communicated candidly and confirmed in writing after every conversation where an exit is a possible outcome.

At the end, the decision follows the plan, not intuition. **Reassign** only if the person acts in good faith and their strengths map to the new role (test: will they be in the top fifth there?), and never hand a struggling PM to your best manager. **Exit**, for someone who tried in good faith, must never be a surprise; be definitive, reference the plan, make clear it's about fit, not worth, name their strengths, and ease the transition. Involve HR from the start.

## 6. Templates

```markdown
## Capability review: <role>, <cycle>
| Area | Capability | Rating | Evidence | Note |
**Spike:** ... **Gap that matters now:** ...
**Where my view differs from the self-review, and why:** ...

## Development plan (owned by the PM)
Strengths to use more: 1. ... 2. ...
Areas to develop: 1. <capability> — next 30 days: <step> 2. ...
Path to promotion: <what to demonstrate, over what horizon>
Check-ins: <dates>
```
