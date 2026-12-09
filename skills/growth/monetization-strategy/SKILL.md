---
name: monetization-strategy
description: Designs and analyzes how a product captures value. Covers the value metric (feature, usage or outcome based), packaging, price level and billing cadence, where to place monetization friction in the funnel, revenue decomposition (breadth × depth, new vs repeat), cost to serve and gross margin for AI-heavy products, and willingness-to-pay research (Max-Diff, Van Westendorp). Use when choosing or changing a pricing model or value metric, deciding what to give away free, estimating the margin impact of an AI feature, planning pricing research, or splitting revenue into breadth and depth. Price points and tier ladders belong to the pricing skill; revenue reporting and NRR to saas-metrics-and-bizops.
version: 1.0.0
license: MIT
---

# Monetization Strategy

Don't start with "what should we charge?" Start with how price should scale with the value a customer gets, where friction belongs in the funnel, and whether each customer is profitable to serve.

**Ownership:** retention metrics, habit moments and use cases belong to `growth-model`. LTV:CAC, payback, NDR/GDR, ARR waterfalls and cohort charts belong to `saas-metrics-and-bizops`. This skill owns pricing *design* and revenue *decomposition*.

## Step 0: Gather context

Read the project's pricing, ICP and launch-phase docs if they exist. Otherwise ask for: the current plans and prices, who pays (in a multi-sided product, who pays whom), billing cadence, the main variable costs, and any data on willingness to pay. **Don't invent willingness-to-pay figures for a segment.** Unknown numbers stay as placeholders until research fills them in.

## Step 1: Describe the model in four decisions

| Decision | Question | Options |
|---|---|---|
| **Value metric** | What does price scale with? | Features (tiers), usage (seats, contacts, active users), outcome (per lead, per sale) |
| **Package** | What is included at each level? | Capabilities, limits, service levels |
| **Price level** | How much? | Measured as average annual revenue per *customer* (not per user) |
| **Cadence** | When do they pay? | Free → per transaction → monthly → annual → multi-year |

Value metric trade-off:
- **Feature-based:** the customer can predict cost easily, but price is weakly tied to the value they get, and growth inside an account is limited.
- **Usage-based:** a balanced option. Expansion happens naturally, but customers must estimate their usage.
- **Outcome-based:** price is most tightly tied to the value received, which usually means the lowest churn and the most expansion. It is the hardest to predict and to measure.

A common path: feature tiers early (simple to explain) → a hybrid that adds a usage trigger, so accounts upgrade as they grow → an outcome component once you can prove what you caused.

**Multi-sided rule:** if your customers resell to their own audience, decide explicitly whether you take a cut of that revenue. Never compete with your customer's revenue unintentionally.

## Step 2: Place the friction on purpose

Each of the four decisions adds friction. An unpredictable value metric, a new concept the buyer must learn, a high price relative to perceived value, or an upfront annual payment all slow the purchase.

| Funnel stage | Low friction gives you | Watch out for |
|---|---|---|
| Acquisition | More signups and trials | Lower-quality users |
| Engagement | Habits form | Free users who never convert |
| **Conversion** | This is the monetization gate | Too much friction means low conversion; too little means low ARPU |
| Retention | Easy renewals | Annual plans *add* friction at purchase but *improve* retention |

Build a friction map: for each stage, write the current friction, the ideal friction and why. Compare it with competitors' maps.

## Step 3: Decompose revenue

```
Revenue = Breadth (# paying customers) × Depth (revenue per customer)
Depth   = base plan + usage or overage + add-ons (+ revenue share, if any)
```

1. Chart total MRR over time. Check whether growth is accelerating or slowing down.
2. Stack it by plan. Check whether the mix is shifting toward higher plans, which is healthy.
3. Chart breadth and depth separately. Is growth coming from more customers or from more revenue per customer?

**New vs repeat revenue.** Split repeat revenue into existing, expansion, contraction, churned and resurrected. Monthly billing usually converts more new customers but retains fewer. Annual billing does the opposite. In a healthy business, repeat revenue's share grows over time. For the waterfall and NDR math, use `saas-metrics-and-bizops`.

## Step 4: Cost to serve and margin

| Cost | Variable? |
|---|---|
| Model or API inference (tokens, minutes, embeddings) | Variable with usage. Often the biggest variable cost in AI products |
| Hosting, search, storage | Semi-variable |
| Support and onboarding | Semi-variable with the number of customers |
| Product maintenance | Fixed |

```
Gross margin   = revenue − cost to serve
Gross margin % = gross margin / revenue
Contribution   = gross margin − acquisition cost
```

**The tension in AI products:** more engagement is good for retention but raises inference cost. To manage it: choose the model per feature (small models for simple tasks), cache answers, batch anything that isn't real time, and use usage limits by plan where needed. Track margin by plan. Lower plans are often thin.

## Step 5: Willingness-to-pay research

Four questions to answer: what to charge for and what to give away free, what customers will pay *more* for, which segments will pay more and for what, and how much to charge. Willingness to pay depends on the use case, the persona or firmographics, and how much they use the product.

- **Qualitative first** when you are pre-product-market-fit, have few customers, or the category is new: founder interviews and card sorting.
- **Quantitative** once you have a larger reachable base: **Max-Diff** (respondents pick the most and least valued item from rotating sets of 3–5, which produces a relative ranking) plus **Van Westendorp** (four price questions: too cheap, bargain, getting expensive, too expensive). Use the intersection convention in `references/pricing-research.md`, say which one you used, report a range per segment rather than a price, and confirm with a price test in `pricing`.
- Segment respondents by use case, customer size, revenue tier and tenure.

Use the results three ways: to set roadmap priorities, to design packages, and to decide what to highlight on the pricing page.

The methods, the attribute list template and the decision tree for billing cadence are in `references/pricing-research.md`.

## Step 6: Choose the billing cadence

```
Do customers want to pay?  no → free or freemium, with a path to conversion
  yes → is usage frequency steady?  yes (low variance) → per transaction
        no (high variance) → recurring
           do habits form quickly?  yes → monthly
                                    no  → annual (protects the slow ramp)
```

To find the time to habit, use the habit-moment method in `growth-model`.

## Approval gate

Pricing changes, discounts and live price tests affect real customers and revenue. Prepare the analysis and the proposal, and **a human decides and publishes** them.

Setting the actual price points, discounts, regional prices, price increases and price tests: see `pricing`.

## Deliverables

Templates are in `references/templates.md`: Monetization Model, Revenue Analysis, Pricing Research Plan, Plan Comparison.

<!-- provenance: ported from DuoAI agent monetization-strategist.md, scrubbed 2026-11-29 -->
