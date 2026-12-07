---
name: pricing
description: Sets and changes prices once the monetization model is chosen — value-based price points, tier ladders and fences, discount and annual-plan policy, regional pricing (purchasing-power and currency), price increases for existing customers (grandfathering, notice, communication), price tests (new-visitor A/B, geo, painted door, sales quotes), elasticity and a revenue-impact model that nets conversion, ARPU, churn and margin. Use when someone asks "what should we charge", "should we raise prices", "how much discount for annual", "price for Brazil/India vs US", "how do we test a price", "will this price change grow revenue", or needs a pricing page or a price-change rollout plan.
version: 1.0.0
license: MIT
---

# Pricing

This skill turns a monetization model into numbers people pay, and changes those numbers safely. **Upstream:** `monetization-strategy` decides *what* you charge for (value metric, packaging, free vs paid, billing cadence) and runs willingness-to-pay research. **Downstream:** `conversion-optimization` for the pricing page, `saas-metrics-and-bizops` for LTV/CAC and payback, `legal-terms` for consumer-law exposure.

Every number in a pricing recommendation carries its source: research, test, benchmark or assumption. Assumptions are labelled as such and get a sensitivity range. The ranges below marked *rule of thumb* are common practice, not evidence: treat them as assumptions.

## Step 0: Context

Collect before proposing anything:
- the current model and plans; who buys (self-serve or sales-led, B2C or B2B); markets and currencies;
- the funnel and unit economics by plan: trial-to-paid, ARPU, churn, gross margin, cost to serve (AI-heavy products: cost per active user per month);
- existing willingness-to-pay evidence, competitor and substitute prices, last price change and what happened;
- the goal: more revenue, more customers, better margin, moving people up-tier, or entering a market. **One primary goal.**

## Step 1: Anchor the price on value, then check it against alternatives

1. **Economic value to the customer.** Estimate the value of the next-best alternative (what they would do or pay otherwise), then add the differentiated value you create (time saved × value of time, revenue gained, cost avoided, risk reduced) and subtract switching costs. Price captures a share of the differentiated value, *rule of thumb* 10–30% for new categories and more where you are the clear standard.
2. **Reference points.** Map competitors and substitutes, including "do nothing", spreadsheets and hiring someone, on a value-versus-price chart. Decide where you want to sit and why.
3. **Floor.** Price must cover cost to serve at the target gross margin, at realistic, not average, heavy-user usage. For AI features, model the 90th-percentile user.
4. **Willingness-to-pay evidence** (from `monetization-strategy` research) narrows the range. Without it, propose a range and a test, not a single number.

Output: a **price range** with the reasoning for its floor, anchor and ceiling.

## Step 2: Build the ladder

- **2–4 tiers.** Each tier targets a named segment and job, and is separated by a **fence** that the segment naturally crosses: usage limits, seats, advanced features, support or SLA, compliance. Fences must be hard to game and easy to understand.
- **Spacing.** Adjacent tiers often sit 2–3× apart (*rule of thumb*). The middle tier is the one you want most people to buy: make it the visual default.
- **Decoy and anchor.** A high tier (or "contact sales") anchors the rest; it must still be a real offer.
- **Free or trial.** Free tiers acquire, trials convert. Choose based on time-to-value: a short time-to-value suits a trial; a long one or network effects suit a free tier.
- **Price endings and display.** Use round numbers in B2B and charm pricing only in B2C if tested. Show the monthly equivalent and the annual total honestly.

## Step 3: Discount and billing policy

- **Annual plans:** a discount of 15–20% (about two months free) is a *rule of thumb*. Make sure the cash-flow gain and lower churn are worth the ARPU given up.
- **Discount rules for sales-led deals:** a maximum discount per approver level, give-gets (a discount in exchange for a longer term, a case study or prepayment), and an expiry on every quote.
- **Promotions:** time-boxed, never on the core list price in a way that resets the reference price. Track a promo cohort's retention separately; it is usually worse.
- **No hidden fees** or drip pricing. They raise refunds, chargebacks and consumer-law risk.

## Step 4: Regional pricing

- Decide between **one global price in USD**, **localized currency at parity**, or **purchasing-power-adjusted tiers** (for example, Brazil or India at 40–60% of US list, a *rule of thumb*).
- Guard against arbitrage: price by billing country plus payment method, with VPN-resistant checks where the gap is large.
- Localize taxes (VAT/GST and local invoicing rules), payment methods (Pix, boleto, UPI, cards with installments) and rounding (R$49, not R$47.83).
- Re-check every 6–12 months for FX drift. Write down the rule for when FX moves trigger a change.

## Step 5: Changing prices for existing customers

1. **Segment** who is affected and how much each segment's bill changes.
2. **Choose a policy:**
   - grandfather everyone (lowest risk, slowest revenue);
   - grandfather for N months;
   - move everyone with added value;
   - move only new customers.
3. **Model the churn risk** by segment. The highest risk is low-usage customers who see a big percentage increase.
4. **Notice period** of at least 30 days (often legally required; check `legal-terms`). Explain the reason in terms of value delivered, show the old and new price clearly, and offer a lock-in (annual at the old price).
5. **Monitor** cancellations, downgrades, support tickets and refund requests daily for 2–4 weeks, with a pre-agreed rollback trigger.

## Step 6: Test the price

| Method | Use when | Watch out |
|---|---|---|
| A/B on **new visitors only** | Self-serve with enough traffic | Never show two prices to the same person; randomize by visitor and keep the assignment sticky |
| Geo or market split | Traffic is too low for A/B, or regional pricing is the question | Markets differ in more than price |
| Painted door / fake tier | Testing demand for a new tier | Be honest at the click ("coming soon"), and do not take payment |
| Sales quote ranges | Sales-led | Log every quote and outcome; track win rate and discount |
| Sequential (before/after) | Last resort | Seasonality and mix shifts confound it |

Decide the **primary metric before launching**: revenue per visitor or per trial, not conversion alone. Run the test long enough to see the first renewal or churn signal where possible. Size and read it with the experiment method in `product-analytics` (`references/experiment-readout.md`).

## Step 7: Revenue-impact model

For each scenario (current, proposed, and a pessimistic case):

```
revenue per 1,000 visitors = visitors × visit→trial × trial→paid × ARPU
12-month value per cohort  = paid customers × ARPU × Σ retention(m), for m = 1..12
gross profit               = 12-month value × gross margin (after cost to serve)
```

- **Breakeven conversion drop:** a price increase of +p% breaks even on revenue if conversion falls by less than p / (1 + p). For example, +20% price breaks even at −16.7% conversion.
- Report the **range**, the assumptions driving it, and which test result would change the decision. Never add metrics of different natures together (for example revenue plus GMV).

## Approval gate

Publishing a price, changing live plans, emailing customers about a price change or launching a price test are decisions for a human owner. Draft the plan, copy and configuration; do not apply them. Price communication to existing customers also goes through `legal-terms` review.

## Deliverables

- **Pricing recommendation (one page):** goal; range with floor, anchor and ceiling and their sources; proposed ladder with fences; discount and regional policy; revenue-impact range; risks; the test that would change the decision.
- **Price-change rollout plan:** affected segments; policy; timeline; notice copy; monitoring dashboard; rollback trigger.
- **Price test plan:** hypothesis, method, primary metric, sample and duration, guardrails, and decision rules.

Worked formulas and a fictional example are in `references/pricing-math.md`.

<!-- provenance: written from the author's own product-practice notes, 2026-11-30 -->
