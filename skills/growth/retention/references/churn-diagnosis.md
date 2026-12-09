# Churn diagnosis: curves, segments, leading indicators and the two kinds of churn

Read this when retention is worse than expected, before proposing a fix, and
when working on dunning, exit surveys or the cancellation flow.

Growth accounting (inflows and outflows by state), quick ratio and NDR/GDR are
in `saas-metrics-and-bizops`; use them as the top line of the diagnosis.

---

## 1. Cohort views

A cohort table answers different questions depending on how it is shown. Pick
the view that matches the question.

| View | Question it answers |
|---|---|
| **Absolute remaining** | How many from the starting group are still active after N periods? |
| **Percent remaining** | What share is still active? (the classic retention curve) |
| **Absolute lost this period** | How many went dormant in that specific period? Sizes the prize of an intervention there |
| **Percent lost this period** | Where in the lifecycle do we lose the most? |
| **Difference from the average cohort** | Which cohorts are outliers, up or down? |

Plot curves on the retention metric (the value action at the natural cadence),
not on logins or revenue. A product with a weekly cadence measured monthly
looks healthier than it is.

Also plot the **cumulative active base** built from stacked cohorts. If every
curve decays to zero, the stacked chart flattens and then falls even while
acquisition continues.

**Reading a cohort heatmap** (cohorts as rows, age as columns, colour by the
percent-remaining value):

| Pattern | Usually means | Check |
|---|---|---|
| **Vertical band** (one age column darker or lighter for every cohort) | A lifecycle moment: the end of a trial, a billing date, a course module that loses people | The product or billing event at that age |
| **Diagonal band** (one calendar period across cohorts of different ages) | A calendar event hit everyone at once: an outage, a release, a price change, a holiday | The release and incident timeline for that date |
| **Horizontal band** (one cohort row unlike its neighbours) | A different intake: a campaign, a channel, a promotion, a tracking change | Acquisition source and promo for that cohort |
| **Gradient down the rows** (newer cohorts lighter or darker at the same age) | The product or the intake is getting better or worse | Which ages diverge first: early = activation, late = engagement |

Read the pattern on the percent view, then size it on the absolute-lost view.
Ignore cells with small counts (show n in each cell or hide cells under a
stated minimum).

## 2. Diagnosis in three layers

**Layer 1, top line**
- Shape of the curve: decays to zero, flattens low, slow slope, smile.
- Retention rate where the curve **flattens** (not the value at an arbitrary period).
- Time to habit.
- Quick ratio and the inflow/outflow waterfall (from `saas-metrics-and-bizops`).
- Required retention: instead of copying an industry benchmark, extend the
  average curve over several years, estimate yearly value per customer, and
  build a grid of "share of market captured × retention rate" to see which
  combinations produce the business you want. Benchmarks are anomaly
  detectors, not targets.

**Layer 2, trends**
- **Shift:** are newer cohorts above or below older ones, and does the gap
  appear early (activation) or widen later (engagement)?
- **Slope:** is the average period-over-period loss in the flat part rising?
  Losing half a point per period and two points per period are different
  businesses.
- **Outliers:** which cohorts break the pattern, and what happened to them
  (campaign, release, pricing, seasonality)? Diagonal bands are calendar
  events.

**Layer 3, segments.** Repeat layer 1 and 2 numbers for each cut:
persona · acquisition source and campaign · device and permissions granted ·
geography · plan and billing period · product area used · "did X within the
first D days" · "did X at least N times in the first D days". The last two
feed activation work.

Segmentation does not prove cause; it produces hypotheses.

## 3. Leading indicators and "at risk"

Three ways to define at risk, from cheapest to most expensive:

| Method | Examples | Cost |
|---|---|---|
| **Warning actions** | Visited cancel or billing page, became a detractor, filed a complaint, exported their data, removed the integration, downgraded | Low |
| **Engagement decline** | Dropped a tier, missed the cadence for one period after a streak, breadth shrinking | Medium |
| **Predictive score** | A model that scores churn probability per user | High: data, a modeler, and monitoring |

Validate each indicator like an activation metric: how many flagged users went
dormant, how many dormant users were flagged, and how early the flag fired.
A flag that fires the day before cancellation leaves no time to act.

**Prevention beats resurrection.** An at-risk user is still in the product
(every lever is available: product, messages, incentives, people) and has not
decided yet. A dormant user has decided and will look for reasons to have been
right; only outside channels reach them.

Prevention strategies:
- **Reinforce the reason they chose you.** Increase the moments that already
  deliver value; surface value they are not noticing (progress made, content
  saved, a result they achieved).
- **Transition use cases** for people who are leaving because they finished
  (passed the exam, completed the course). A discount does not help; a next,
  more frequent use case does.
- **Offer a pause** where the need is seasonal. Paused is a state, not churn.

## 4. Voluntary vs involuntary

Size both buckets before investing. Involuntary churn is often the cheaper win
because the user did not decide to leave and may still open email.

### 4.1 Involuntary: product-caused

- **Login friction.** Long-tenured users forget the password or which email
  they used; a couple of failed attempts and they move on. Instrument failed
  logins by method and app version **before** any authentication change ships.
- **Lost entry points.** A browser extension disappeared, a new device, an app
  update that logged people out.
- **Undelivered email.** Measure delivery and bounce by mailbox domain; a
  provider rejecting your mail silently creates dormancy.
- **Fraud-rule false positives.** An auto-block that catches real customers is
  churn nobody labels as churn.
- **Life changes.** Changed job or school. The only lever is having collected a
  backup contact earlier.

### 4.2 Involuntary: failed payments and dunning

Think in three moments:

| When | What to do |
|---|---|
| **Before** | Warn before a card expires; ask for a backup payment method; prefer methods that fail less for your market |
| **At failure** | Clear in-product banner; email or message with a **one-click link to the payment screen** (not a multi-step path); a grace period with limited access instead of an instant lockout |
| **After** | A retry schedule spread over days and timed to likely paydays; reminders that stop as soon as payment succeeds; a final notice before downgrade |

Payment-side levers to review with the payment provider:
1. Payment method mix (some methods fail far less than cards in some markets).
2. Retry cadence and use of decline codes (do not retry hard declines blindly).
3. **Card-updater services** that refresh expired or reissued cards
   automatically. Often a setting, not a project.
4. Removing checks that decline good charges (strict address matching, for example).
5. A backup provider or routing for retries.
6. Flagging charges correctly as recurring, which usually raises approval rates.

Measure: share of failed charges recovered, by reason and by day since failure;
revenue recovered; involuntary churn as a share of all churn. Make sure
"active" in billing means a successful charge, not just a status flag.

### 4.3 Voluntary: exit surveys and reasons

**Survey design**
- One required reason from a fixed list, one optional free-text field, at the
  moment of cancellation. A follow-up email survey a week later catches people
  who left without cancelling.
- Keep the list stable over time so trends are comparable.
- **Read the free text.** A large "other" bucket that nobody reads is the most
  common waste in churn analysis. Code it into the taxonomy regularly.

**Reason taxonomy** (adapt the labels, keep the structure):

| Reason | Usual response |
|---|---|
| Got the value, no repeatable use case | Add a recurring use case before they finish |
| Product does not do what they need (or they think so) | Close the gap or fix the perception |
| A promise was not delivered | Fix the promise in acquisition or the product |
| Habit too demanding to keep | Lighter cadence, reminders that respect the natural frequency |
| Price versus the alternative | Downgrade, smaller plan, billing period (see `pricing`) |
| Competitor moved | Respond with what is new, not with a discount |
| Finished or paused, satisfied | Pause option, return path; not a save offer |
| Payment or account problem | Route to involuntary fixes |

Separate **satisfied leavers** from **dissatisfied leavers**. They need opposite
responses, and treating seasonal pauses with discounts trains customers to
cancel for a deal.

### 4.4 Cancellation flow

A cancel flow inverts the usual conversion rules: it reminds people of the
value, shows what they would lose, and asks a question. Steps:

1. The account page restates value and shows alternatives (pause, downgrade,
   switch billing period) next to the cancel option.
2. On cancel, show what they lose, personalized (progress, certificates,
   saved material).
3. Ask the reason, and **answer that reason** with a matching way out
   (paused for exam season → pause; too expensive → smaller plan; missing
   feature → what exists or is coming; bug → help).
4. Confirm cancellation plainly and offer an easy way back.

Limits: friction has a ceiling. Hidden cancel paths, mandatory phone calls and
dark patterns trade churn for reputation and complaints, and many jurisdictions
require cancellation to be as easy as signup. **Check the legal floor with
`legal-terms` before adding any friction.** Every save offer and flow change is
approved by a human before launch.
