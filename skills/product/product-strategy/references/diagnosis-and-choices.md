# Diagnosis and the core strategic choices

Read this when running a full strategy refresh, or when one of the five choices (segment, problem, value pillars, differentiation, channel and model fit) is in dispute.

All examples use **Acme Learning**, a fictional SaaS that sells short skills courses to individual professionals (B2C) and team plans to companies (B2B). Every number below is invented.

---

## §1 Diagnose the current position

Answer each question with evidence and tag it **measured** (from data you can reproduce), **inferred** (reasoned from partial data) or **assumed** (belief, not yet checked).

| Area | Questions | Typical evidence |
|---|---|---|
| Retention by segment | Which segments, roles and use cases still use the product after 30, 90, 180 days? Which acquisition sources bring them? | Retention cohorts cut by segment and source |
| Job hired for | Which use cases repeat? Which are one-and-done? | Event frequency histograms, interviews |
| Alternatives | What would users do if the product disappeared tomorrow? | Survey ("what would you use instead?"), churn reasons |
| Value delivery | Which benefits are widely adopted? Which predict retention? Where is the gap between the two? | Adoption by feature × retention lift |
| Business model | Revenue per paying account per year; cost to serve; which channels that revenue can pay for | Billing data, unit economics |
| Core health | Is early retention stable? Is net growth positive without heroics? | Growth accounting, cohort curves |
| Org reality | Is anyone actually staffed on the thing the diagnosis says matters most? | Team charters, current roadmap |

**Watch for definition changes.** Before blaming a market shift, check whether a metric changed meaning (a new signup field, a tracking change, a redefined "active").

**Two segment traits are not the same group.** "Users who declare role X at signup" and "users who arrived through channel Y" may overlap only partly. Don't merge their numbers into one claim.

Output a **Position Diagnosis** (template in `narrative-and-roadmap.md`): 6–10 findings, each tagged, plus the 3–5 open questions that would most change the strategy if answered.

> *Acme example.* Acme believes its core user is "any professional who wants to upskill." The diagnosis shows that people learning for a specific certification retain at 2× the rate of casual browsers (fictional), and that team-plan seats retain better than individual subscriptions. Nobody is staffed on certification paths. Those three findings reshape everything below.

---

## §2 Target segment: narrowing in rings

**Method.**
1. Write the broadest plausible market.
2. Draw narrower rings, each a hypothesis about who you serve best. Narrow on attributes such as use case, role, demographics (B2C) or firmographics (B2B), and behavior or attitude.
3. Confirm each ring with data: retention, satisfaction, willingness to pay, referral rate.
4. Next to every ring, write the reason in one line. A ring without a reason is a preference.

> *Acme example.*
> - Broadest: anyone who wants to learn something online
> - Ring 1: working professionals improving job skills (reason: payers, not hobbyists)
> - Ring 2: professionals preparing for a recognized credential (reason: retention 2× casual browsers, fictional)
> - Ring 3: credential-seekers whose employer pays or reimburses (reason: lower churn, path to team plans)

**Rules.**
- Narrowing decides what you *build for first*. Everyone outside the ring is still welcome as a customer.
- Expand to the next ring only when the current one is well served (high satisfaction and stable retention).
- A broad target is the most common cause of an unfocused product.

---

## §3 Problem: outcome, motivation, gaps

Users describe their immediate obstacle. Strategy needs the level above it.

| Element | Question |
|---|---|
| Desired outcome | What end result does the person want? |
| Motivation | Why does that outcome matter to them (money, status, risk, identity)? |
| Gaps in alternatives | For each current alternative, where does it fall short? |
| Reframed problem | The statement at the level where *every* alternative fails at once |

> *Acme example.*
> - Outcome: pass the credential exam and get the promotion or role it unlocks.
> - Motivation: career progress; failing costs money and time and is visible to the employer.
> - Gaps: free videos are unstructured; a general-purpose AI assistant explains well but does not know the exam blueprint or track readiness; bootcamps are expensive and slow.
> - Reframed: *"Know exactly how ready you are for the exam, and close the remaining gaps in the least time."*

The reframed statement is a filter. "Help people learn" approves anything. "Know your readiness and close the gaps fast" approves a readiness score and rejects a generic content library expansion.

---

## §4 Value pillars

A one-line value proposition leaves gaps that each team fills with its own imagination. Break it into 3–5 pillars.

For each pillar, record:

| Pillar (benefit) | What delivers it | Adoption | Retention signal | Notes |
|---|---|---|---|---|

Then read the table for two uncomfortable patterns:
- **Most adopted, least predictive.** Often a job that a free alternative already does well enough. Investing here grows usage, not loyalty.
- **Most predictive, least discovered.** A discovery problem, not a value problem. Usually the cheapest win in the whole strategy.

Write pillars as benefits ("know your readiness"), never as features ("adaptive quiz engine"). If the pillars read like a feature list, the roadmap will only polish existing features.

---

## §5 Differentiation across the whole field

| Ring | Who | Example for Acme |
|---|---|---|
| Direct | Products built for the same job | Other credential-prep platforms |
| Indirect | What people do with no product | Free videos, study groups, printed guides, doing nothing |
| Adjacent | Players from another market building toward your value | General-purpose AI assistants, employer learning platforms adding prep |

The outer two rings are usually the real threat. For the adjacent ring, list exactly which pillars it can attack and which it cannot. It typically attacks one or two, often the most valued ones.

Then name the **unique attribute**: the thing that makes the pillars hard to replicate. It is rarely the model or the tech stack. It is usually data, distribution, workflow position or trust. Look for evidence that the combination works (for example, users who use both the commodity capability and the proprietary asset retain best). If that combination happens only by accident, promoting it is a strategic priority.

---

## §6 Channel fit and model fit (summary)

Optimizing a channel's conversion is local improvement. Fit means shaping the product to the channel and to the revenue band.

| Main channel | What the product must have |
|---|---|
| Viral / word of mouth | Network value and a short time to value |
| Content (incl. user-generated) | Content that is easy to create and index |
| Paid | Very short time to value, because paid visitors arrive with low intent |
| Sales | A product that satisfies both the buyer and the end user, who are different people |

| Revenue per paying account | Typical fit pattern |
|---|---|
| Very low | Network effects or effortless content creation; volume is everything |
| Low (prosumer) | Casual exposure of the product to non-users (shared outputs, invites, "made with" marks) |
| Mid (small business) | High satisfaction and self-serve onboarding |
| High (mid-market) | Self-serve plus some customization and assisted sales |
| Very high (enterprise) | Depth, customization, a sales and success team |

Note the friction rule: low signup friction suits organic growth; switching to a frictionless free entry while still buying paid traffic changes the economics of the channel. Hand channel loops to `growth-model` and pricing to `monetization-strategy`.
