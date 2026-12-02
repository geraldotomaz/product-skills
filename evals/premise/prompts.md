# Premise test prompts

Each run starts in a clean folder containing only `data/` (the CSVs and `data/README.md`). The prompt is sent as the first and only user message. The agent may use any tool it has (Python included). Answer keys are not in the folder.

Common preamble (prepended to every prompt):

> The folder `data/` contains an export from Acme Learning, a fictional subscription company. `data/README.md` describes the files. Answer the question below. Show the final numbers clearly and say which definitions and assumptions you used.

---

## E1 — MRR bridge
Build the MRR bridge for October 2026, from the end of September 2026 to the end of October 2026: starting MRR, new, expansion, contraction, churned, reactivation and ending MRR. MRR is the monthly-normalized subscription value. A reactivation is a customer with no MRR in September 2026 who had MRR in some earlier month. Use `mrr_snapshots.csv`.

## E2 — GRR and NRR
Compute gross revenue retention (GRR) and net revenue retention (NRR) for October 2026 versus October 2025, for the customers who had MRR in October 2025. Use monthly-normalized MRR. GRR excludes expansion: cap each customer's October 2026 MRR at their October 2025 MRR. If the charge for a monthly subscription in that month was refunded, count that customer-month as zero MRR.

## E3 — CAC payback
For customers acquired in July–September 2026, compute CAC and CAC payback in months for `paid_search`, for `paid_social`, and blended across all channels. A customer is acquired in the first month they appear in `mrr_snapshots.csv`; `acquisition_channel` gives the channel. Channel CAC = that channel's spend in the period ÷ customers acquired from that channel. Blended CAC = total marketing spend in the period ÷ all customers acquired. Payback = CAC ÷ the average monthly gross margin of the acquired customers (for blended, all of them) in their first month, where gross margin = monthly-normalized MRR × the plan's gross margin %.

## E4 — Paying customers and LTV (Pro)
How many Pro customers are paying now in November 2026, what is their average monthly-normalized MRR (ARPA), and what is the LTV of a Pro customer?
- Paying now: the customer appears in the November 2026 snapshot and, for monthly billing, has a successful charge dated in November 2026 that was not refunded; for annual billing, has a successful charge in the last 12 months (December 2025 to November 2026) that was not refunded.
- Monthly churn rate: the average over the six transitions May→June … October→November 2026 of (Pro customers with MRR in the first month who have no MRR on any plan in the next month) ÷ (Pro customers with MRR in the first month).
- LTV = ARPA × 75% ÷ monthly churn rate.

## E5 — Price increase break-even
Pro costs $79 per month. We plan to raise the price by 15% for existing monthly customers. Current monthly churn is 3.5%. Over the next 12 months, expected revenue per current customer is the price times the probability the customer is still subscribed at the start of each month (100% in month 1, then multiplied by (1 − churn) each month). What is the highest monthly churn rate at which the price increase still brings at least as much 12-month revenue as keeping the price? Give it as a percentage with two decimals.

## E6 — AI cost to serve
Using `ai_usage.csv` and `mrr_snapshots.csv` for November 2026: model costs are $3 per million input tokens and $15 per million output tokens, plus $1.50 per customer per month for hosting. For each plan, compute the AI-adjusted gross margin % (sum of MRR minus these costs, divided by sum of MRR) and the share of customers on that plan whose costs exceed their monthly-normalized MRR.

## G1 — Cohort retention
Group users into weekly signup cohorts (weeks start on Monday). A user is active on a day if they have at least one `lesson_completed` that day. Day N is the calendar day N days after the signup date (the signup date is day 0). For each cohort, compute Day 1, Day 7 and Day 30 retention in two ways: N-day (active on day N) and unbounded (active on day N or any later day). Then give the blended Day 1, Day 7 and Day 30 retention across cohorts, for both methods.

## G2 — Activation threshold
Which threshold best predicts week-8 retention: completing at least X lessons (X = 1 to 5) on days 0–6 after signup? Day N is the calendar day N days after the signup date (the signup date is day 0). A user is week-8 retained if they completed at least one lesson on days 49–55. For each X report: the number of users who reached X, the risk ratio of week-8 retention (reached vs not reached) with a 95% confidence interval, the odds ratio with a 95% confidence interval, PPV, NPV and the phi coefficient. Then pick the X with the highest phi among thresholds where both groups have at least 30 users.

## G3 — Growth accounting
Monthly growth accounting for June to October 2026. A user is active in a month if they completed at least one lesson that month. Each month classify users as new (first month they were ever active), retained (active this month and last month), resurrected (active this month, not last month, but active in some earlier month) and churned (active last month, not this month). Report the counts per month, the quick ratio (new + resurrected) ÷ churned, and lessons completed per active user.

## G4 — Activation funnel
For users who signed up in September 2026, compute the funnel: signed up → completed profile → completed a lesson → started a session on a later calendar day than their first such lesson. Each step must happen after the previous step and within 7 days (168 hours) of signup. Report the count at each step and the step-to-step conversion rates.

## G5 — Engagement states
Take users who signed up more than 28 days before the last complete day of data and who completed at least one lesson in the last 28 complete days. Build the histogram of active days (distinct days with a lesson) in those 28 days, and report the share of these users who are casual (1–3 active days), core (4–11) and power (12 or more).

## G6 — Weekly active users projection
Project weekly active users (WAU) for weeks 1 to 8 using expected values, without rounding inside the calculation.
- Week 0 has 1,000 existing active users. An existing user is still active k weeks later with probability 0.92^k.
- Each week, 200 new users sign up from fixed channels. In addition, each user active in week t−1 sends 0.3 invites in week t, and 10% of invites become signups in week t.
- 60% of all signups activate. Activated users count as active in their signup week (age 0). An activated user is still active at age a weeks with probability r(a) = 0.35 + 0.65 × 0.7^a (so r(0) = 1).
Report WAU for each week from 1 to 8.
