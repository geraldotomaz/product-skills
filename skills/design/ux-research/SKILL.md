---
name: ux-research
description: Plans, runs and synthesizes primary user research, working backwards from the product decision it must inform. Chooses between interviews, usability tests, surveys, diary studies and analytics; sets sample sizes; writes interview guides about past behavior instead of opinions; synthesizes with affinity mapping into atomic insights with confidence levels; hands off a research-to-design brief; and handles consent, PII and ethics. Use when someone asks "should we interview users about X", "write an interview guide", "plan a usability test", "how many users do we need", "design a survey", "synthesize these interview notes", "what did research actually show", "turn findings into a design brief", or before committing to a roadmap bet that rests on assumptions about users.
version: 1.0.0
license: MIT
---

# UX research

Primary research that changes a decision. Research that cannot change what the team does next is theatre: skip it or rescope it. This skill covers the full loop: **decision → question → method → recruit → run → synthesize → brief**.

Secondary research (forums, reviews, app stores, competitor mentions) belongs to `market-mining`. Run it first when the space is new: it tells you which questions are worth asking people directly. Flow and interaction work that follows research belongs to `ux-designer`. Turning findings into a chosen problem, and testing demand before building (fake door, concierge, pre-orders), belongs to `product-discovery`.

**If a skill named here is not installed** (each plugin installs one category), say so, use the project's own equivalent if it has one, or do that step yourself and name the missing skill.

## Step 0: Gather context

Read the project's product context first (personas, ICP, roadmap, prior research repository, analytics dashboards). Then establish:

1. **The decision.** What will the team decide, by when, and who decides? ("Acme Learning decides in three weeks whether to build cohort-based courses or improve self-paced ones.")
2. **What we already know.** Existing research, analytics, support tickets, `market-mining` output. Never re-ask a question the data already answers.
3. **The riskiest assumption.** The belief that, if wrong, makes the decision wrong.
4. **Constraints.** Budget, timeline, access to users, incentives, legal requirements (consent, data residency, minors).

If the user cannot name a decision, help them find one before planning anything.

## Step 1: Work backwards from the decision

Write a one-page research plan (template in `references/plan-and-guides.md`):

| Field | Example (Acme Learning) |
|---|---|
| Decision | Build cohorts or improve self-paced in Q1 |
| Riskiest assumption | Learners drop out because they feel alone, not because content is too long |
| Research questions (≤ 5) | When did recent drop-outs last open a lesson? What happened that week? Who, if anyone, did they talk to about the course? |
| What would change our mind | If fewer than 3 of 10 drop-outs mention isolation or accountability unprompted, we deprioritize cohorts |
| Method | 10 interviews with learners who stopped in the last 60 days + funnel analysis |
| Timeline / owner | 2 weeks, research lead + PM |

The **"what would change our mind"** line is mandatory. It is set before fieldwork, so results cannot be bent to fit a conclusion afterwards.

## Step 2: Choose the method

Pick by the kind of question, not by habit. Details and pitfalls in `references/methods-and-sampling.md`.

| Question type | Best method | Typical size |
|---|---|---|
| Why do people do X? What is the job? | Interviews (past behavior) | 6–12 per segment |
| Can people use this design? | Moderated usability test | 5 per round, iterate |
| Where in the flow do people drop? | Product analytics / funnels | All traffic |
| How common is X across the base? | Survey | 100+ per segment for proportions |
| How does behavior unfold over weeks? | Diary study | 8–15 for 1–4 weeks |
| Which of two versions performs better? | A/B test (hand to `conversion-optimization`) | Power calculation |
| Do people understand the page in seconds? | Five-second / first-click test | 20–50 |

Rules of thumb:
- **Qual finds, quant sizes.** Interviews tell you what exists; surveys and analytics tell you how much. Do not report "60% of interviewees" from 10 people.
- **Behavior beats attitude.** What people did last Tuesday is evidence; what they say they would do is a weak signal.
- **Triangulate.** A strong insight is seen in at least two sources (for example interview + analytics).

## Step 3: Recruit

- Write a **screener** that filters on behavior ("completed fewer than half the lessons of a course started in the last 60 days"), not identity labels alone.
- Include at least one **disconfirming segment** (for example learners who finished) so you can see what is different.
- Avoid recruiting only power users, friends of the team or people who answered every past survey.
- Offer a fair incentive and state it in the invite. Never tie the incentive to giving positive feedback.

## Step 4: Write the guide

Interview guides ask about **specific past episodes**, not hypotheticals. Full guide template and question bank in `references/plan-and-guides.md`.

Good: "Tell me about the last time you opened an Acme course. What were you doing just before?"
Bad: "Would you use a study group feature?" / "How much would you pay for…?" / "Don't you find it hard to stay motivated?"

Structure: warm-up (5 min) → context and the last real episode (20 min) → probes on moments of struggle, workarounds and who else was involved (15 min) → reaction to a stimulus only if needed (10 min) → wrap-up and "what should I have asked?" (5 min).

Usability test scripts give **tasks with a goal, not instructions** ("You want to pick up where you left off yesterday" rather than "Click Continue"). Ask participants to think aloud; do not help unless they are stuck for over two minutes, and record that as a failure.

## Step 5: Run sessions

- Two people per session where possible: one moderates, one takes timestamped notes.
- Silence is a tool. Wait for answers; do not fill pauses with suggestions.
- Follow up with "What happened next?", "Can you show me?", "Why was that a problem?".
- Debrief for 10 minutes after every session: top three surprises, quotes, and anything that contradicts the riskiest assumption.

## Step 6: Synthesize

Method and templates in `references/synthesis.md`. In short:

1. **Atomize.** Break notes into single observations, each tagged with participant ID and source.
2. **Affinity map.** Cluster observations bottom-up; name clusters only after they form. Do not start from the interview guide's sections.
3. **Write atomic insights.** One sentence each: *observation → so what*. Example: "7 of 10 drop-outs stopped in the week a work deadline hit, and none had told anyone they were taking the course → accountability is absent exactly when it matters most."
4. **Grade confidence.**
   - **High:** seen in ≥ 2 sources, multiple segments, no strong contradicting evidence.
   - **Medium:** consistent in one source, or several participants in one segment.
   - **Low:** one or two participants, or inferred. Label it as a hypothesis to test.
5. **Check against the plan.** Compare to the "what would change our mind" line. Say plainly whether the riskiest assumption held.

Keep a repository of atomic insights (spreadsheet, Notion, Dovetail or plain Markdown) so future studies build on them.

## Step 7: Research-to-design brief

Hand off to `ux-designer` (and the PM) with a brief, not a deck of quotes:

```
Decision: …                     Recommendation: …
Riskiest assumption held? Yes / No / Partly — evidence: …
Top insights (with confidence): 1… 2… 3…
Jobs and moments to design for: …
Design principles implied: e.g. "make commitment visible to someone else"
Open questions and how to answer them next: …
Do not design for: … (what the evidence rules out)
```

## Ethics, consent and PII (non-negotiable)

- **Informed consent** before every session: purpose, recording, how data is stored, who sees it, how long it is kept, right to stop at any time without losing the incentive. Get it in writing or recorded.
- **Minors and vulnerable groups** need guardian consent and extra review. If Acme Learning's users include under-18s, get legal review before recruiting them.
- **Minimize PII.** Replace names with participant IDs (P01, P02) in notes and insights. Store the ID-to-person key separately with restricted access. Blur faces and screens with personal data in clips shared beyond the research team.
- **Retention.** Delete raw recordings on the agreed schedule (for example 90 days) and follow the applicable privacy law (GDPR, LGPD, CCPA).
- **No deception** beyond what the method needs (for example a prototype is fine; pretending a fake feature exists to collect payment is not, unless disclosed afterwards and approved).
- **Do not use AI transcription or summarization tools on recordings** unless consent covers it and the tool's data terms are approved by the team.

## Human approval gates

Get explicit human approval before: sending recruitment messages or surveys to real users, offering incentives, sharing recordings or quotes outside the research team, and publishing findings to the wider company or externally. Drafting plans, guides and syntheses needs no approval.

## Output

Write in the user's language. Default deliverables: research plan, screener, interview or test guide, synthesis with atomic insights and confidence, research-to-design brief. Templates are in `references/`.

## References

- `references/methods-and-sampling.md`: method selection, sample sizes, survey design, diary studies, analytics
- `references/plan-and-guides.md`: research plan, screener, interview guide and usability test script templates
- `references/synthesis.md`: affinity mapping, atomic insight format, confidence grading, readout

<!-- provenance: written from the author's own product-design practice, 2026-11-30 -->
