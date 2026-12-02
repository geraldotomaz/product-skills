# Conventions: the choices that change the number

Most disagreements about SaaS metrics are not arithmetic errors. They are two
people using different conventions without saying so. Pick one per metric, write
it next to the number, and keep it fixed across periods.

Every answer that reports one of these metrics ends with a **convention line**,
for example: "MRR = list price normalized to a month (annual ÷ 12); paying =
successful, non-refunded charge within the billing cycle plus 7 days' grace;
LTV on gross margin."

---

## 1. MRR

- **Normalize to a month.** Annual plans count as the annual amount ÷ 12, even
  when the annual price is a discounted multiple of the monthly price (for
  example 10× monthly). Dividing by that multiple, or summing the raw annual
  price, is the most common MRR error.
- **Entitlement MRR vs collected cash.** Subscription snapshots show what
  customers are entitled to; payments show what was collected. They differ by
  failed charges, refunds, prepaid annual cash and timing. Say which one a
  number is. Board MRR is usually entitlement; cash planning uses collected.
- **Bridge:** start + new + expansion + reactivation − contraction − churn =
  end. Reactivation is a customer with no MRR last period who had MRR earlier;
  keep it apart from new. Check that the bridge adds up exactly.

## 2. Paying customers

A row in the subscription table is not proof of payment. Default definition:

> **Paying now** = active in the current period **and** has a successful charge
> that was not refunded, dated within the current billing cycle (monthly: this
> month; annual: the last 12 months) plus a stated grace period for retries.

- Match refunds to the charge they reverse (by charge id), not by date.
- A failed charge followed by a successful retry is paying; a failed charge with
  no success inside the grace period is at risk, not paying.
- Report both numbers when they differ: "1,240 active subscriptions, 1,198 paying".

## 3. Churn rate

- **Logo churn (monthly)** = customers with MRR at the start of the month and
  none at the end ÷ customers with MRR at the start. A customer who moves to
  another plan is not churned; that is contraction or expansion.
- Per plan or segment, average several monthly transitions instead of trusting
  one month, and show the count behind each rate.
- **Revenue churn** uses MRR instead of customer counts. Say which one an LTV
  uses.

## 4. LTV

| Variant | Formula | Use |
|---|---|---|
| **Margin LTV (default)** | ARPA × gross margin % ÷ monthly churn rate | Comparing with CAC, deciding spend |
| Revenue LTV | ARPA ÷ monthly churn rate (or ARPA × average lifetime) | Only when margin is unknown; label it as revenue |
| Horizon LTV | Σ over N months of ARPA × margin × survival(m) | When churn is not constant or the horizon is capped |

- ARPA is monthly-normalized MRR per paying customer, from the same population
  as the churn rate.
- 1 ÷ churn is the expected lifetime only under constant churn. If lifetime
  comes out longer than the company or the product is old, cap it (for
  example 36 or 60 months) and say so.
- Compute per plan or segment; a blended LTV hides the mix.

## 5. CAC and payback

- **Channel CAC** = that channel's spend in the period ÷ customers acquired from
  that channel in the period. **Blended CAC** = all acquisition spend ÷ all new
  customers. State which spend lines are in each; brand or awareness spend has
  no attributed customers and belongs only in blended.
- **Payback (default)** = CAC ÷ (ARPA of acquired customers × gross margin %).
  Payback on revenue (÷ ARPA) looks faster than it is; label it if used.
- Acquisition month = the first month a customer appears with MRR.
- A blended CAC that includes free channels (referral, organic) is lower than
  any paid channel; never use it to justify paid spend.

## 6. NRR and GRR

- **Cohort:** customers with MRR in the start month. **End:** the same customers
  in the same month one year later (or the stated window). New customers are
  excluded.
- **NRR** = cohort MRR at end ÷ cohort MRR at start.
- **GRR** = Σ min(customer MRR at end, customer MRR at start) ÷ cohort MRR at
  start. Cap per customer, not on the total.
- State the window (trailing 12 months, Oct→Oct) and show a second window when
  the number is used for a decision; one month can be an outlier.

## 7. Reading the data before the metric

- Check the billing-interval column and what the price column means (period
  price or monthly price).
- Look for payments dated after the export date, duplicate charges, and
  customers with refunds in the same month as the charge.
- Separate data quality notes from conclusions in the answer.
