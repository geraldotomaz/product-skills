# Influencing executives and boards; stakeholder alignment

Read this before a conversation with executives or a board where you need something (a decision, resources, action, input or alignment), when resources keep going to other teams, or when peer functions want opposite things.

For narrative structure and rehearsal, use `strategic-storytelling`. Examples use the fictional **Acme Learning**.

---

## 1. Executive empathy

The trap: treating an executive as an extension of your team and assuming their priorities are yours ("if I do well, my boss does well"). Managing up then focuses on *your* needs, when the job is to **give them leverage**.

Reframe from "what are my priorities and how can my executive help?" to **"what are my executive's goals, and what do I need to support them best?"**

Product is so central that it's easy to assume product's top priority is the company's top priority. It often isn't. Larger scope doesn't give an executive more time to think and guide; it forces ruthless prioritization and constant context switching.

Two extremes to avoid:

| Extreme | Looks like | Why it fails |
|---|---|---|
| Wanting prescriptive direction | Hesitating to act outside what the exec thinks; asking for detailed instructions | They don't have the bandwidth to direct at that level; you become low-leverage |
| "Bring solutions, not problems" taken too far | Minimizing the input you ask for | Over time it disconnects the exec from the team's work, turns them into an approver instead of a collaborator, and erodes their trust |

The leverage you want is to **amplify** the executive's input, not avoid it. A good executive can walk in with a fraction of the context and spot what's off; give them the chance to.

## 2. Trust: credibility × alignment

Trust brings agency: new resources, green lights, sharper priorities and context, backing on controversial calls, removal of process obstacles, alignment with other leaders.

Leaders expect approval to follow the quality of the idea or the size of the need. Executives make too many decisions for that; they use heuristics. Every team needs more resources; the real question is **where limited resources produce the most return**, and the answer goes to the leaders they trust to convert them into impact.

The loop runs both ways: get the most from what you have → trust grows → approvals get easier → more resources. Or: under-deliver with what you have → trust erodes → approvals get harder → fewer resources.

A practical consequence: frame resource asks as **incremental impact on things already on the executive's radar** ("with one more engineer we can also take on the renewal-reminder work you flagged"), and deliver on what you have before asking for more. A leader whose team keeps growing while results lag will eventually lose the executive's confidence, even though headcount growth looks like success from outside.

**Two components**
- **Credibility**: how well you performed when given backing. The more senior you are, the more it means *forecasting impact and then delivering it*.
- **Alignment**: how close what you want is to what matters most to them. Their first question: "is this what I would do in their place?"

**How far the executive has to stretch for you**

| Level | Executive's stance | Cost if it fails |
|---|---|---|
| Agrees | Would do the same | Almost none; they read it as their own misjudgment |
| Trusts | "Not sure it's right, but I trust your judgment" | Some credibility, cushioned (they share responsibility) |
| Tolerates | "I don't think it's right, but I'll let you" | High risk, high return: impressive if right, costly if wrong |
| Blocks | "I don't think it's right and I won't allow it" | Depends on how good your case was and how well you disagree-and-commit. Pushing after a veto erodes trust further |

Most leaders start with low credibility and high alignment, taking more prescriptive direction while learning the business, then climb on credibility. The goal isn't to sit safely at the top: the highest-leverage leaders consistently deliver **beyond** expectations, which requires smart risk. When a smart risk fails, don't bet bigger to win it back; step back toward alignment (understand what's top of mind for the exec, make sure your work supports it, and communicate context, opportunity and impact better) until credibility recovers.

## 3. Clear asks

Know what you're asking for. Classic failure: you come for approval of a finished plan and get an open brainstorm before you finish slide three. Faced with option A or B, many senior executives pick C; they're adding value from principles with limited context.

**Name the type of ask at the start**

| Type | Example | Context to prepare |
|---|---|---|
| Decision | Do we prioritize team plans or the individual plan next quarter? | The options, what's off the table, what was considered and rejected, which inputs matter, the trade-offs and risks |
| Resources | Approve another PM for the team-plans group | Cost, benefit, opportunity cost, what happens if it doesn't come |
| Action | Review the quarterly goals before Friday | The difficulty they'll face, how urgent, why only they can do it |
| Input | Context from the last board meeting to inform a strategic choice | What context you have, what they have, your gaps, the outcome you want |
| Alignment | Flag a people issue that may need escalation later | How it affects them, future implications, when it comes back |

The most common error is not saying which type it is, so the executive treats a decision request as an FYI.

**Right context, not more context.** The urge is to explain everything: situation, work done, options analyzed, obstacles overcome. That buries the news. The detailed thinking that got you to a clear decision overloads a necessarily short meeting and sends executives away more confused than confident.

**Own the conversation's outcome.** Be proactive rather than reactive. Asked for extra work beyond capacity: reactive is "no way, we're underwater"; proactive is "if we do this, we either drop committed projects or add people, and new people take time to ramp, so we can deliver it about six months later than you're asking." The second gives options, the real constraint, and a signal that you're invested in the best outcome.

## 4. Boards and investors

A board conversation is an executive conversation with less context, less time and higher stakes.

- **Pre-read does the work.** Send it early enough to be read. Lead with the ask and the answer, then the evidence. Put methodology in an appendix.
- **One page of strategy, not a roadmap dump.** Use the one-pager from `product-strategy`. Boards engage with choices and trade-offs, not feature lists.
- **Forecast, then report against the forecast.** Credibility with a board is built by saying what will happen and then showing it did (or explaining precisely why not).
- **Bring the reds.** Name the biggest risk and your plan before someone else finds it.
- **Coordinate with the CEO.** Never surprise the CEO in a board setting; pre-align on the ask and on anything sensitive.
- **Human checkpoint:** board and investor materials are drafted here and sent only by the owner after explicit approval. Remove internal numbers the owner hasn't cleared.

```markdown
# <Topic> — board pre-read
**The ask:** <decision / input / alignment> — by <date>
**Answer in one paragraph:** ...
**Why now:** ...
**What we forecast last time vs what happened:** ...
**Options considered:** A / B / (off the table: ...)
**Risks and what we're doing about them:** ...
**Appendix:** method, data sources
```

## 5. Stakeholder alignment across functions

Cross-functional collaboration is often seen as a chore, as politics, or as avoidable. It's a superpower: other functions will be better than you at parts of the launch, and many successful features only work because of a strong partnership with, say, marketing.

- Use the decision roles in `decision-rights.md` §3 for each objective: who decides, shapes, advises, is informed. Set them per objective, owned by the objective's owner.
- Map each stakeholder's goals and the metric they're judged on. Misaligned incentives explain most standoffs.
- Pre-wire important meetings with 1:1s (see `strategic-storytelling` for the method).
- When two functions want opposite things, decide with a point of view and give the other side the rationale and an escalation path. Don't ship the compromise as a setting.
- Give the same goal to interdependent teams on shared initiatives.

```markdown
## Exec ask: <title>
**Type:** decision / resources / action / input / alignment
**What I need, by when:** ...
**Why it matters to <exec>'s goals:** ...
**Context (only what's needed):** ...
**Options and my recommendation:** ...
**If not:** <cost / what changes>
```
