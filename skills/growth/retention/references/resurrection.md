# Resurrection: bringing dormant users back, and proving it worked

Read this before proposing any win-back campaign, re-engagement sequence or
return offer.

---

## 1. The gate

| Curve | What resurrection can do |
|---|---|
| Flattens somewhere, slow decline | Move it from acceptable to good, sometimes toward a smile |
| Decays toward zero | Almost nothing; the problem is activation or fit |

If users never formed a habit, there is no habit to restore. A campaign on a
decaying curve buys clicks, burns the channel and can create negative word of
mouth, costs that never show up in the campaign report.

Check the curve on a **complete** data source. If a product area that drives
retention is missing from the query, the curve looks worse than it is and the
wrong lever gets chosen.

## 2. Size the pool honestly

### 2.1 Return probability by time dormant (measure it first)

1. **Dormant** = no core action for D periods in a row, with D from the
   natural cadence (for a weekly product, 2–3 weeks without activity).
2. For every user who ever became dormant, record how long they stayed
   dormant and whether they came back (censored if the data ends first).
3. For each dormancy length d: P(return | dormant for d) = users who returned
   after being dormant at least d ÷ users who were ever dormant at least d
   and could be observed afterwards. Equivalently 1 − (still dormant ÷ ever
   dormant at d).
4. Plot it. Where it falls near zero (for example under 2–3% per period), call
   those users **churned** and drop them from win-back pools; that cut-off is
   data, not taste.
5. Split never-activated users out: they never had a habit to restore and
   need re-onboarding, not a win-back message. Where billing data exists, also
   split voluntary from involuntary (failed payment) dormancy.

### 2.2 Shrink the pool

Shrink the number step by step and show every step:

1. all inactive users
2. minus those who never activated
3. minus those dormant beyond the point where return is negligible
4. times a realistic response rate for the channel
5. times the share that **re-establishes the habit** (not the share that clicks)
6. minus natural return (people who would come back anyway)

Example (fictional, Acme Learning): 40,000 inactive learners → 18,000 ever
activated → 9,000 dormant under six months → 900 respond → 270 form the
weekly habit again → about 100 above the holdout's natural return. The
opportunity is the last number.

## 3. Why people come back

Common reasons for a voluntary return:
- **Something new** fixes the reason they left (a feature, integration, content).
- **A new use case** that fits their current life.
- **A natural high-intent moment:** a new semester, a new job, a deadline, a
  certification renewal, the start of the year.
- **A relevant event** in their account or network (a friend joined, new
  content in a topic they followed, progress about to expire).
- **An incentive** that lowers the cost of trying again.
- **The alternative disappointed them.**

The message has to match the reason they left (see the taxonomy in
`churn-diagnosis.md`):

| They left because | Lead with |
|---|---|
| Missing capability, competitor moved | What is new since they left |
| No repeatable use case | A new use case |
| Price | An incentive or smaller plan (policy owned by `pricing`) |
| Habit too demanding | A lighter way to use the product |
| Any reason | A natural high-intent moment |

**Incentives must reward repeated use, not a single return.** A discount spread
over several months buys the time needed to rebuild a habit; a one-off
discount buys one visit. Do not let win-back discounts become cheaper than
staying, or customers learn to churn for deals.

## 4. Timing and triggers

- **Activity-based:** something happened in their account or network. Usually
  the strongest.
- **Sequence-based:** steps counted from the dormancy date. The chance of return
  drops quickly with time dormant; long sequences mostly spend money.
- **Calendar-based:** seasonal moments, launches.

Dormant users do not see in-product messages. Channels are external: email,
paid retargeting, push only if still installed and permitted, direct mail in
some businesses. Respect opt-outs and frequency caps across all campaigns.

**Involuntary dormancy first.** Users lost to failed payments or login problems
did not decide to leave; recovering them is cheaper and does not depend on the
curve shape (see `churn-diagnosis.md` §4).

## 5. Re-onboarding: the step most teams skip

Bringing someone back to the same experience that made them leave wastes the
win. A returning user needs a short activation path:

- show what changed and what they missed (new content, progress others made,
  updates in things they follow);
- offer a one-click reset where stale state was part of the problem (an
  outdated plan, a cluttered library, a stale feed);
- guide them straight to the core action;
- **check what they will hit first:** expired credits, a retired plan, an
  unpaid invoice, a broken login. Fix these before inviting anyone back.

## 6. Measuring natural vs induced return

Some dormant users come back on their own. That **natural return rate** is the
baseline, not zero.

- Hold out a random control group from every campaign (typically 10-20% of
  eligible users, large enough to detect the expected lift).
- Measure both groups on the same outcome and window: re-established the habit
  (met the retention metric for N periods after return), not opened or clicked.
- Report: eligible → reached → responded → returned → re-established habit,
  for treatment and control, and the difference.
- A campaign whose treatment group returns at a lower rate than control did harm,
  even if it "brought back" many people.
- Track side effects: unsubscribes, spam complaints, support contacts, refunds.
- Watch for return-then-leave: resurrected users who churn again within a
  period or two point to a missing re-onboarding path.

Also report resurrection in growth accounting (resurrected as an inflow) so it
is visible next to new and lost users (`saas-metrics-and-bizops`).

## 7. Approval

Every win-back message, offer or audience is a draft until a human approves it.
The brief states the audience rule, the holdout, the offer and its cost, the
frequency cap, the stop rule and the success metric. Nothing is sent or
scheduled before that sign-off.

## 8. Traps

- Selling resurrection as a big opportunity before shrinking the pool.
- Running a campaign on a curve that decays to zero.
- Measuring against zero instead of a holdout.
- Treating satisfied seasonal leavers as churn and hitting them with discounts.
- Investing in voluntary win-back before fixing involuntary losses.
- Skipping re-onboarding: a click is not a returned user.
