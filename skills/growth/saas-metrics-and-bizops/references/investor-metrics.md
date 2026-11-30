# Investor Metrics: Definitions and Worked Examples

All figures here are fictional.

## Bookings, ARR, billings, revenue

| Metric | Definition | When it is counted |
|---|---|---|
| Bookings | Value of new contracts signed in the period | When the contract is signed |
| ARR | Annualized value of all active recurring contracts | Snapshot at any point in time |
| Billings | Amount invoiced in the period | When the invoice is sent |
| Revenue | Amount earned under accounting rules | Over the service period |

**Example:** in January, a customer signs a 12-month contract at $400 per month.
- Bookings: $4,800 in January
- ARR: $4,800 from January until the contract changes
- Billings: $400 per month if billed monthly, or $4,800 in January if billed annually upfront
- Revenue: $400 per month, recognized as the service is delivered

## ARR bridge

```
Starting ARR        1,000,000
+ New                 180,000
+ Expansion            90,000
+ Resurrected          10,000
− Contraction         (30,000)
− Churn               (70,000)
= Ending ARR        1,180,000
GDR = (1,000,000 − 70,000 − 30,000) / 1,000,000 = 90%
NDR = (1,000,000 + 90,000 − 70,000 − 30,000) / 1,000,000 = 99%
```

This example business keeps customers well (90% GDR), but expansion doesn't yet cover losses (NDR below 100%). Work on expansion paths.

## Rule of 40

| Scenario | Growth | Margin | Sum | Verdict |
|---|---|---|---|---|
| Hypergrowth | 100% | −60% | 40 | Passes: growth justifies the burn |
| Scaling | 40% | 0% | 40 | Passes |
| Mature | 15% | 30% | 45 | Passes |
| Struggling | 10% | 5% | 15 | Fails |

## Magic Number

```
(Q revenue − previous Q revenue) × 4 / previous Q sales and marketing spend
Example: (650k − 600k) × 4 / 250k = 0.8  → efficient; consider investing more
```

## RPO

RPO is deferred revenue (cash received but not yet earned) plus backlog (contracted but not yet billed). Annual and multi-year contracts increase it. Month-to-month plans keep it small.

## TAM, SAM, SOM

- **Bottom-up:** the number of addressable customers in the segment that pricing reaches × average annual spend. Cite your counting sources.
- **Top-down:** analyst market size × the share you can actually serve. Use it only when credible reports exist.
- SAM is the part you can serve with today's product and go-to-market. SOM is the part you can realistically win in the planning horizon.

## Mix of new vs expansion revenue by stage (rule of thumb)

- Early: about 90% new, 10% expansion
- Growth: about 60% new, 40% expansion
- Mature: about 40% new, 60% expansion
