---
name: saas-metrics-and-bizops
description: SaaS and marketplace metrics with explicit conventions - MRR bridges, paying customers, churn, LTV, CAC and payback, NRR/GRR, growth accounting, investor metrics and plans that turn a revenue target into signup targets. Use when someone asks for MRR, NRR, churn, how many paying customers there are, what a customer is worth, whether acquisition pays back, why a revenue or user count changed, or for a metrics review or investor update.
version: 1.0.0
license: MIT
---

# SaaS Metrics and BizOps

This skill connects product, growth, finance and investors. It measures, forecasts and explains performance through inflows and outflows, cohorts and unit economics.

**Ownership:** pricing design and cost to serve belong to `monetization-strategy`. Retention metric definitions and habit loops belong to `growth-model`. This skill owns measurement, accounting, unit economics, investor metrics and planning. Other skills link here for those formulas.

## Step 0: Gather context

Read the project's metrics, pricing and phase docs if they exist. Otherwise ask for: the unit to measure, the period, the data source, the current stage, and the purpose (internal review, board or investor). **Use only the user's real numbers or clearly labeled fictional ones.** Never present an estimate as an actual.

## Step 1: Growth accounting

1. **Pick the unit:** user, customer, paid subscriber or revenue dollar.
2. **Set the period:** day, week, month or quarter.
3. **Define states that don't overlap.** Each unit is in exactly one state at a time.
4. **Map the inflows and outflows** between states.

Typical models:
- **Customer:** New → Free ↔ Paid → Churned, plus Churned → Paid (resurrected)
- **Activity:** New → Casual ↔ Core ↔ Power (tiers as in `retention` Step 4) → Dormant
- **Revenue:** Start + New + Expansion + Resurrected − Contraction − Churn = End

Show it as a waterfall. Example (fictional): start 60, plus 15 new, 6 upgraded and 2 resurrected, minus 4 downgraded and 7 churned, gives 72, a net change of +12.

In early hypergrowth, gross inflows can serve as the north star. Later you must read both sides. Adding 50 and losing 45 is a leaky bucket.

## Step 2: Find out why it changed

| Method | Use when | Reveals |
|---|---|---|
| **Dimensional** | You need to find *which factor* drove the change | Segment, geography, channel, plan, feature use |
| **Cohort** | You need to see a *trend over time* | Whether newer cohorts retain or convert better |

To read the shape of a cohort curve and choose the lever (activation,
engagement or resurrection), use `retention` Step 2. This skill builds the
chart; `retention` owns its reading.

For two-sided products, also test whether demand-side engagement predicts supply-side retention.

## Step 3: PLG funnel and unit economics

Funnel: **signup → activation → paid → expansion → retention**. Define each stage with an observable event and a target, and assign an owner team per stage. The full table is in `references/plg-and-sales.md`.

```
LTV        = ARPA × gross margin % / monthly churn rate   (margin LTV, the default; per plan or segment)
CAC        = acquisition spend / new customers             (channel or blended: say which spend lines)
LTV:CAC    → aim for > 3:1. Below 1:1 loses money; above 5:1 probably means you are under-investing
Payback    = CAC / (ARPA × gross margin %)
             (aim for under 12 months, ideally under 6; plain ARPA overstates speed)
```

The targets above, and the GDR, NDR and Magic Number cut-offs in Step 4, are
common rules of thumb, not evidence: compare with your own history and stage.

**Default conventions** (use these unless the project defines its own):
- **MRR:** annual plans = annual amount ÷ 12; say whether a number is entitlement
  (snapshot) or collected (payments).
- **Paying now:** active this period **and** a successful, non-refunded charge in
  the current billing cycle (monthly: this month; annual: last 12 months) plus a
  stated grace for retries. Match refunds to their charge id. Report active vs
  paying when they differ.
- **Churn:** customers with MRR at the start of the month and none at the end. A move
  to another plan is contraction or expansion, not churn.
- **LTV:** margin LTV (ARPA × gross margin ÷ monthly churn), churn averaged over
  several months, per plan.

End every metric answer with a one-line statement of the conventions used.
More cases (NRR/GRR cohorts, payback variants) are in `references/conventions.md`
inside this skill's base directory; do not search the filesystem for it.

Be careful: more top-of-funnel volume from lower-quality traffic can *lower* activation and conversion. Always check the net effect across stages.

## Step 4: Investor metrics

The definitions and worked examples are in `references/investor-metrics.md`. In short:

- **ARR** is a snapshot of recurring contract value. It is *not* revenue. Keep **bookings** (contracts signed), **billings** (amounts invoiced) and **revenue** (recognized over time) separate.
- **ARR bridge:** End = Start + New + Expansion − Contraction − Churn.
- **GDR** = (Start − Churn − Contraction) / Start. It is never above 100%; a good target is above 90%.
- **NDR** = (Start + Expansion − Churn − Contraction) / Start. Above 100% means existing customers grow on their own ("land and expand"); a strong target is above 120%.
- **Rule of 40:** YoY growth % + profit margin % ≥ 40.
- **Magic Number:** (this quarter's revenue − last quarter's) × 4 / last quarter's sales and marketing spend. Below 0.5, fix the product first; 0.5–0.75, evaluate; above 0.75, invest.
- **RPO:** contracted revenue not yet recognized, made up of deferred revenue plus backlog.
- **TAM:** prefer bottom-up (number of addressable customers × average spend) for new categories. Top-down from analyst reports suits mature markets. Present it in the primary market's currency.

Stage matters. Before product-market fit, Magic Number and Rule of 40 are noise. Track them once paid acquisition starts.

## Step 5: Planning

Planning runs on three horizons: a **strategic plan** (3–5 years, leadership), an **annual plan and budget** (revenue targets, expense limits, headcount; Finance), and **quarterly tracking** (actual vs forecast, root causes, reforecasts; BizOps).

Turn a revenue target into the drivers behind it:

```
ARR target / (ARPU × 12)          = paid customers needed
paid needed / paid-conversion %   = activated customers needed
activated / activation %          = signups needed → per month
```

Plan new and existing revenue separately. Expansion's share should grow as the company matures. The investment focus also shifts with stage: product-market fit and low burn first, then growth rate, then margin and efficiency.

## Step 6: Self-serve to sales

When large accounts appear, feed sales from product usage. Signups drive usage, which produces **product-qualified leads**, which go to sales. Define the PQL signals (usage thresholds, size, tenure). The team roles and post-sale motions are in `references/plg-and-sales.md`.

## Before you answer

Long analyses drift from their rules. Re-check the final answer: MRR
normalized (annual ÷ 12), paying defined by a successful non-refunded charge,
the LTV and payback variant named, the cohort behind every NRR or GRR stated,
and the one-line conventions statement present.

## Answer format

Lead with the answer in one or two sentences, then one table, then the
conventions used in one line and at most three caveats. No restating the
question, no method section unless asked.

## Approval gate

Investor updates, board decks and any externally shared numbers are drafts until a human reviews them. Flag every figure that is an estimate.

## Deliverables

Templates are in `references/templates.md`: Growth Accounting Report, PLG Funnel Report, Investor Dashboard, Financial Plan.

<!-- provenance: ported from DuoAI agent biz-ops-strategist.md, scrubbed 2026-11-29 -->
