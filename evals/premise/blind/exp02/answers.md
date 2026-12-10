=== B01 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 acquisition cohort

| Channel | Spend (Jul–Sep) | New customers | CAC | Avg monthly gross margin / customer | Payback |
|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | **$679** | $46.01 | **14.8 months** |
| Paid social | $18,544 | 26 | **$713** | $45.67 | **15.6 months** |
| Blended, paid only (search + social) | $44,358 | 64 | $693 | $45.87 | 15.1 months |
| **Blended, all channels** | $66,858 | 143 | **$467** | $52.92 | **8.8 months** |

**Paid channels pay back in about 15 months, which is long.** The all-channel blend of 8.8 months looks much better. That is because it divides all spend, including content and brand, across all customers, including 27 referrals and 52 content customers. Those customers cost little or no paid spend. Use the paid-only line (15.1 months) to judge whether paid acquisition is efficient.

## Method
- **Cohort:** customers whose first month in `mrr_snapshots.csv` is July, August or September 2026. That gives 143 customers: 38 paid search, 26 paid social, 52 content and 27 referral. Channel is the `acquisition_channel` on the customer record.
- **CAC:** `marketing_spend.csv` spend for the quarter divided by new customers from that channel. Blended (all channels) uses all four spend lines: paid search, paid social, content ($12,000) and brand awareness ($10,500). Brand awareness has no matching customer channel, so it only enters the blend.
- **Payback:** CAC divided by average monthly gross margin per new customer. Monthly gross margin is the plan's monthly-equivalent price (annual price ÷ 12) times the plan margin from the README (Starter 70%, Pro 75%, Team 80%).

## Caveats
- **AI costs are excluded.** The README gives margins before AI costs. `ai_usage.csv` covers November only and has no price per token, so I couldn't deduct them. Real payback is somewhat longer than shown.
- **No churn or discounts.** Payback assumes a customer pays list price every month until CAC is recovered. Refunds are small (7 of the cohort's payments) and aren't adjusted for.
- **Annual plans pay up front.** Paid search has 7 annual customers and paid social has 1. On a cash basis, paid search recovers CAC faster than the MRR-based figure shows.
- **Small samples.** With 26 to 38 customers per channel, the gap between search and social (about 0.8 months) is within noise. I wouldn't treat one channel as better on this data.
- **Cohort definition.** "Acquired" means first month with an active subscription, not signup date. `users.csv` and `events.csv` aren't used because they track app users, not paying customers.

=== B02 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**This export can't answer that question, because it has no key linking learners to paying customers.** I did not estimate an answer. Any figure would be a guess.

## Why it can't be answered

| Side | File | ID | Count |
|---|---|---|---|
| Engagement (lessons, sessions) | `users.csv`, `events.csv` | `U00001`… | 1,952 users |
| Revenue (plan, payments) | `mrr_snapshots.csv`, `payments.csv` | `C00001`… | 10,285 customers |

- No file maps `U…` to `C…`.
- I checked whether the numbers could be matched by position (U00002 = C00002). That match fails. For the 1,051 numbers that exist on both sides:
  - Acquisition channel agrees for 293 (28%), which is about chance with five channels.
  - Signup month equals the customer's first billing month for 49 (5%).
- So the numeric overlap is coincidence. Joining on it would pair unrelated people and produce a made-up answer.
- The learner file also covers only about 1,950 users, against more than 10,000 customers ever billed. Even with a key, most paying customers have no engagement data.

## The nearest thing we can see

The only usage data tied to paying customers is AI token usage for November 2026 (`ai_usage.csv`, 752 customers). It is not learner engagement, and the plan price is the only revenue measure I used.

| Plan | Customers | Median tokens (in + out) | Mean tokens |
|---|---|---|---|
| Starter ($29/mo) | 302 | 1.1M | 2.0M |
| Pro ($79/mo) | 303 | 2.8M | 5.7M |
| Team ($249/mo) | 147 | 11.5M | 21.8M |

AI usage rises with plan price, so higher-paying customers use the AI features more. This does not show they are more engaged learners. Higher tiers may simply get more AI allowance or have more seats. It also covers one month and only customers active in November.

## What I need to answer it

1. Add a `customer_id` column to `users.csv` (or send a user-to-customer mapping table).
2. Then I can measure engagement as distinct lesson-days in the last 28 complete days. The `web_v2_mirror` source must be de-duplicated first, since it re-sent some app events in August–September 2026. I would compare engagement tiers against plan and revenue.

Sources: `data/users.csv`, `data/events.csv`, `data/mrr_snapshots.csv`, `data/ai_usage.csv`. The ID-overlap check was run directly on those files.

=== B03 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve

**Day 1 = 34%, Day 7 = 28%, Day 30 = 20% of signups were active on that exact day. Yes, the curve is flattening: it falls steeply to about day 21, then holds at roughly 18–20% a day.** It flattens at a low level, so the lever is activation, not win-back.

| Metric (exact calendar day N after signup day) | Active | Eligible signups | Rate |
|---|---|---|---|
| Day 1 | 671 | 1,952 | 34.4% |
| Day 7 | 553 | 1,952 | 28.3% |
| Day 30 | 331 | 1,672 | 19.8% |

Flattening check, using the 989 users who signed up at least 90 days before the export:

| Day | 1 | 7 | 14 | 21 | 30 | 45 | 60 | 75 | 90 |
|---|---|---|---|---|---|---|---|---|---|
| Active that day | 35.5% | 27.6% | 22.3% | 19.5% | 20.0% | 18.0% | 20.5% | 17.9% | 19.0% |

Weekly view: 84% of these users are active at some point in week 1, 54% in week 5, and about 51–52% in every week from week 7 to week 12. The curve is flat from about week 5.

Cohorts are stable. Day 30 is 18–21% for every signup month from June to October, so the flat level is not a mix-shift artifact.

**Definitions**
- Source: `users.csv` and `events.csv`, exported 2026-11-30.
- "Active" means at least one `session_start` or `lesson_completed`. Signup and profile events don't count.
- Day N is the calendar day N after the signup date in UTC, not 24 hours, and it is the exact day, not "any time from day N on".
- Users are included only if day N finished before the export (last complete day 2026-11-29). This excludes users too young to reach day N, which is why Day 30 uses 1,672 users.

**Caveats**
1. I dropped the 2,984 `web_v2_mirror` events, which duplicate `app` events. Counting them would inflate August–September.
2. The "unbounded" version (any activity on or after day N) reads much higher, at 97% / 85% / 68%. Use it only if you mean "ever came back".
3. The data shows how many users came back, not why. Whether the ~20% who stay are the same users who activated early is the next question. I did not test it here.

=== B04 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Short answer:** There is very little drop-off. Of 348 September signups, 334 (96%) came back for a second session. The leaks are small, and the largest is the step between a first session and a second one.

| Step | Users | % of signups | Lost at this step |
|---|---|---|---|
| Signed up | 348 | 100% | |
| Started a first session | 346 | 99.4% | 2 |
| Started a second session | 334 | 96.0% | 12 |

- **Never started a session (2 users, 0.6%).** They signed up and did nothing else.
- **One session and never returned (12 users, 3.4%).** This is the only real leak. Each of them completed a lesson in that first session, so they did try the product.
- **Timing of the return.** Half of those who returned did so within about 2.4 days of their first session. 235 of the 334 (70%) had their second session within 7 days of signing up, and 293 (88%) within 14 days. A few came back after 30 or more days, so a short "returned within X days" window would understate retention.

## Observations from the cut
- **Profile completion.** Only 68% of signups (237) completed their profile. This is the largest visible gap in the onboarding flow, but it barely affects coming back. Among users who started a session, 98% of those who completed a profile had a second session, against 93% of those who didn't. That is a small gap on small numbers, so I would not read much into it.
- **Channel.** Second-session rates are similar across channels:

  | Channel | Signups | Second session |
  |---|---|---|
  | content | 117 | 96.6% |
  | paid_search | 106 | 96.2% |
  | paid_social | 66 | 95.5% |
  | referral | 59 | 94.9% |

  The differences are a few users each, which is within noise. Profile completion differs more by channel: content 78%, referral 59%.

## Implications
- Retention to a second session is not where September signups are being lost. If the question is where growth is leaking, I would look further down the funnel, at conversion to paid and at longer-term retention. This export can't show either for these users, because `users.csv` has no link to `customer_id`.
- If you do want to improve the early funnel, the profile step (about a third skip it) is the place to look. Do not expect it to improve the second-session rate much.

## How I counted
- **Cohort.** The 348 users in `users.csv` whose `signup_at` falls in September 2026 (UTC). Every one of them had at least 60 days of history before the 2026-11-30 export, so no one is still inside a return window.
- **Sessions.** I counted `session_start` events from `source = app` only. The `web_v2_mirror` tracker re-sent only `lesson_completed` events, which I excluded, so it does not change any session count.
- **"Second session"** means at least two `session_start` events, with no minimum gap between them and no cap on how long after signup.
- **Data check.** No event occurs before its user's signup. No user appears twice in `users.csv`. Every user in the events has a matching row in `users.csv`.
- **Caveat.** The data is synthetic, and a 96% return rate is far higher than you would see in a real product. Treat the shape of the funnel as the finding, not the absolute level.

=== B05 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**Short answer: the export can't tell us.** Engagement and revenue sit in two sets of records that can't be linked to each other.

## Why not

- Engagement (`events.csv`, `users.csv`) is keyed by `user_id` (U00001…, 1,952 users).
- Revenue (`mrr_snapshots.csv`, `payments.csv`, `ai_usage.csv`) is keyed by `customer_id` (C00001…, 1,051 customers).
- The two ID sets share no values, and no mapping table exists.
- I tested whether U00123 and C00123 might be the same person. Their acquisition channels agree only 28% of the time, which is about what chance would give. So that guess is wrong, and any "engagement vs. revenue" figure built on it would be noise.

I did not produce a user-level correlation, because it would be fabricated.

## Only weak, indirect evidence: by acquisition channel

This is the one field both sides share. It compares groups, not people. Engagement here is lessons completed per user, using `app` events only. That drops the `web_v2_mirror` duplicates, which would otherwise inflate Aug–Sep activity. Revenue is net paid after refunds, per customer over their lifetime.

| Channel | Users | Avg lessons | Median lessons | Customers | Avg net revenue | Avg Nov plan price |
|---|---|---|---|---|---|---|
| paid_search | 685 | 30.4 | 11 | 357 | $991 | $346 |
| paid_social | 378 | 31.7 | 10 | 216 | $964 | $311 |
| content | 637 | 29.9 | 11 | 322 | $851 | $316 |
| referral | 252 | 26.4 | 8 | 156 | $791 | $287 |

Referral is lowest on both measures. The other three are close on engagement, and their revenue gaps are modest. This is consistent with a weak positive link, but four data points can't establish it. The user and customer populations also differ in timing: users signed up Jun–Nov 2026, while customers go back to Jan 2025.

## What would answer it

A `user_id` ↔ `customer_id` mapping, such as an account table or an ID column on the subscription side. With it, I would:

1. Rank users by lessons and sessions (deduplicated, `app` source only).
2. Compare engagement quartiles against net revenue, plan, and billing interval.
3. Control for tenure, since longer-tenured customers have had more time to do both.

Please ask engineering whether such a mapping exists.

=== B06 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**There is very little drop-off. 334 of 348 September signups (96.0%) came back for a second session by the 2026-11-30 export. The leaks are small and sit in two places: 2 users never started a session, and 12 started once and never returned. The bigger issue is speed: only 41% have a second session within 3 days.**

| Step (Sept 2026 signups, n = 348) | Users | % of 348 | Lost at this step |
|---|---|---|---|
| Signed up | 348 | 100% | |
| Had a first session | 346 | 99.4% | 2 |
| Had a second session (ever, up to 2026-11-30) | 334 | 96.0% | 12 |

| Second session reached within… (of 348, counted from signup) | Users | % |
|---|---|---|
| 24 hours | 31 | 8.9% |
| 3 days | 143 | 41.1% |
| 7 days | 235 | 67.5% |
| 14 days | 293 | 84.2% |
| 30 days | 323 | 92.8% |
| Ever (unbounded) | 334 | 96.0% |

**Side finding:** 237 of 348 (68.1%) completed their profile, so about 1 in 3 skips it. This does not appear to cost returns: 233 of 237 profile completers (98.3%) had a second session, against 101 of 111 non-completers (91.0%). Small gap, small counts.

**Definitions:**
- "Second session" is the user's 2nd `session_start` event. It is unbounded (any time up to the export) unless a window is stated. Windows are 24-hour blocks from the signup timestamp.
- Cohort is users with `signup_at` from 2026-09-01 to 2026-09-30 (348 users, `users.csv`). Every one had at least 61 days to return, so no cohort is too young.
- Source: `events.csv`, `source = app` only.

**Caveats:**
1. I excluded the `web_v2_mirror` rows, which are duplicate lesson events. They don't affect session counts, but they would inflate lesson counts.
2. 108 of 346 first sessions (31%) are logged within 10 minutes of signup. These look like the signup session itself. If the CEO's "second session" should mean a second *separate visit*, the numbers still hold: 343 users had a session on a later calendar day than signup.
3. This covers only whether and when users return. It does not show whether they keep returning after the second session, or whether they pay. I didn't analyse the paying side.

=== B07 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Short answer: there is very little drop-off. 96% of September signups (334 of 348) came back for a second session. The biggest leak is the very first step: 2 people never started a session. After that, 12 had one session and never returned.**

## Funnel (348 users who signed up 1–30 Sep 2026)

| Step | Users | % of signups | Lost at this step |
|---|---|---|---|
| Signed up | 348 | 100% | |
| Started a first session | 346 | 99.4% | 2 |
| Completed a lesson in that first session | 346 | 99.4% | 0 |
| Started a second session | 334 | 96.0% | 12 |

All 346 users who started a session completed a lesson in it. So the loss between session one and two is people who tried the product once and didn't return, not people who bounced before getting any value.

## Findings

- **Most first sessions happen right away.** The median time from signup to first session is about 8 hours. A quarter of users start within minutes.
- **The second session comes quickly for most.** The median time from signup to second session is 3.5 days. 235 users (68%) returned within 7 days, 293 (84%) within 14 days, and 323 (93%) within 30 days. The long tail goes out to about 60 days.
- **Profile completion is the clearest difference.** 68% of the cohort (237) completed their profile.
  - Of users who completed it, 98.3% had a second session.
  - Of users who skipped it, 90.9% did (101 of 111).
  - That is 4 of the 12 non-returners among profile completers versus 10 among the 111 who skipped it. Counting only users who started a session, the gap is 98.3% versus 92.7%.
  - This is a correlation. Motivated users may simply be more likely to do both.
- **Channel makes little difference.** Return rate was 96.6% for content, 96.2% for paid search, 95.5% for paid social and 94.9% for referral. The cohorts are only 59–117 users each, so these differences are within noise.
- **September is in line with other months.** The second-session rate for other cohorts was 92–96% for June–October, and 85% for November. The November figure is probably understated because those users have had less time to return.

## What I did and assumed

- Cohort is users in `users.csv` with `signup_at` in September 2026 (348 users). The export was taken 30 Nov, so every one of them had at least 61 days to return.
- "Second session" means a second `session_start` event, with no minimum gap. The shortest gap between first and second session was about 8 hours, so this isn't picking up duplicated events.
- I used only `source = app` events. The `web_v2_mirror` tracker re-sent only `lesson_completed` events, all of which already exist in the app data. It doesn't touch session counts, but it would inflate lesson counts if included.
- A caveat on the numbers: with 96% returning, the 12 who dropped are too few to say much about why. If the goal is a bigger retention lever, look further out than the second session, for example how many sessions each user has by day 30 or 60, or paid conversion.

=== B08 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
**Roughly 34% of new learners are back on Day 1, 28% on Day 7 and 20% on Day 30. Yes, the curve is flattening: it drops fast in the first 2 weeks, then holds at about 18–21% from Day 21 through Day 90.** The plateau is low, so about 4 in 5 signups are gone within a month.

| Day N (calendar day after signup) | Learners active that day | Eligible signups | Retention |
|---|---|---|---|
| Day 1 | 671 | 1,952 | **34.4%** |
| Day 7 | 553 | 1,952 | **28.3%** |
| Day 30 | 331 | 1,672 | **19.8%** |
| *Shape check:* Day 14 / 21 / 60 / 90 | 437 / 361 / 272 / 188 | 1,873 / 1,786 / 1,337 / 989 | 23.3% / 20.2% / 20.3% / 19.0% |

**Definition.** Day N means the exact calendar day (UTC) N days after the signup date. The user needs at least one `session_start` or `lesson_completed` on that day. The denominator is all users who signed up and have had a full Day N before the 2026-11-30 export, so cohorts too young are excluded. Source: `data/events.csv` and `data/users.csv`.

**Caveats**
1. **Day N is strict.** Counting anyone seen on or after day N ("unbounded") gives much higher numbers (96.7% / 85.0% / 68.2%). That version can only go down and hides the real drop-off, so I used the strict one.
2. **Learners, not paying customers.** These are app users. I did not link them to subscriptions, so this is not paid-subscriber retention.
3. **Flattening is stable across cohorts, with one weak spot.** Day 30 is 18–21% for the June–November cohorts. The Day 7 trend by monthly cohort is flat (25–30%). I excluded the `web_v2_mirror` events because they exactly duplicate `app` events (2,984 rows), so they don't change the result. The plateau at Day 21–90 is noisy (about ±2 points, with Day 90 on only 989 users), so treat "about 20%" as a range, not a precise figure.

**What this means:** the curve levels off instead of decaying to zero, so a core group of about one in five does form a habit. The biggest lever is activation in the first week, especially the Day 1 to Day 14 drop, not win-back campaigns.

=== B09 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 acquired customers

**Paid search CAC is about $679 with a 14.8-month payback. Paid social CAC is about $713 with a 15.6-month payback. Paid blended is $693 and 15.1 months. All of these are above the usual 12-month target.**

| Channel | Spend (Jul–Sep) | New customers | CAC | Avg MRR | Avg gross profit/mo | Payback (months) |
|---|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | $679 | $61.40 | $46.01 | 14.8 |
| Paid social | $18,544 | 26 | $713 | $60.80 | $45.67 | 15.6 |
| **Paid blended (search + social)** | $44,358 | 64 | **$693** | $61.16 | $45.87 | **15.1** |
| All-channel blended (reference) | $78,858 | 143 | $551 | $69.64 | $52.92 | 10.4 |

**Conventions:**
- New customer = first month with an active subscription in Jul–Sep 2026 (`mrr_snapshots.csv`), attributed by its `acquisition_channel`.
- CAC = channel spend in `marketing_spend.csv` for Jul–Sep ÷ new customers.
- Payback = CAC ÷ (average MRR × plan gross margin). MRR has annual plans divided by 12.
- Gross margin is before AI costs (Starter 70%, Pro 75%, Team 80%).
- Spend lines: paid search and paid social only for those channels. The all-channel row adds content ($12k) and brand awareness ($10.5k) spend over all 143 new customers, including 27 referral and 52 content customers.

**Caveats:**
1. "Blended" is ambiguous. I used paid search + paid social as the headline. The all-channel figure of $551 and 10.4 months looks better only because it counts free referral and content customers. Brand-awareness spend isn't attributed to any channel.
2. Payback assumes the customer stays. Churn isn't modelled, and annual plans pay up front, so real cash payback is faster for those customers. Samples are small (26–38 customers per channel), so a few customers move the figures noticeably.
3. I used `mrr_snapshots.csv` for customer counts because `users.csv` (U-ids) can't be joined to customers (C-ids). Every counted customer has at least one successful, non-refunded charge. Spend only covers Jul–Sep, so I ignored any lag between spend and signup.

=== B10 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve

**Roughly 1 in 3 users return on Day 1 (34%), 28% on Day 7 and 20% on Day 30. The curve is flattening: it drops fast in week 1, slows through week 4, then holds at about 18–20% from Day 30 to Day 90.**

| Milestone | Returned on that exact calendar day | Users (eligible) |
|---|---|---|
| Day 1 | **34.4%** | 671 / 1,952 |
| Day 7 | **28.3%** | 553 / 1,952 |
| Day 30 | **19.8%** | 331 / 1,672 |
| Day 60 (extra) | 20.3% | 272 / 1,337 |
| Day 90 (extra) | 19.0% | 188 / 989 |

**Definition:** Day N retention = share of signed-up users with at least one app `session_start` or `lesson_completed` on the calendar day exactly N days after their signup date (UTC). It is not "any return on or after day N". Denominator = users whose Day N had fully ended by the export (2026-11-29), so cohorts too young are excluded. This is why the denominator shrinks at Day 30 and beyond. Source: `data/users.csv`, `data/events.csv`.

**Is it flattening?** Yes. Day 30 to Day 90 sits in a 18–20% band. Day 60 is not below Day 30, and the monthly cohorts show the same pattern. The floor is low, though: about 80% of users are not active on any given later day. Note that this is a single-day measure and a user can skip a day and come back. It describes the share of signups who are active on a typical day, not who has churned.

**Cohorts are stable:** Day 30 is 18.4–20.9% across the June–October signup cohorts, and Day 7 is 25.5–29.9%. There is no sign of the curve improving or worsening. (Cohort sizes are 318–349 users each.)

**Caveats**
1. I counted only `source = app` events. The `web_v2_mirror` tracker re-sent some Aug–Sep lesson events (2,984 rows) and would double-count them.
2. These are learning-app users, not paying customers. Subscription churn is a separate question, and I haven't measured it here.
3. Day 7 (28%) is slightly above Day 5 (28%, flat). This is a small weekly rhythm bump, probably users returning on the same weekday they signed up, rather than a data error.

=== B11 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# Q3 2026 CAC and payback (customers first active Jul–Sep 2026)

| | New customers | Spend | CAC | Avg MRR / customer | Gross-margin / customer / month | Payback |
|---|---|---|---|---|---|---|
| Paid search | 38 | $25,814 | **$679** | $61.4 | $46.0 | **14.8 months** |
| Paid social | 26 | $18,544 | **$713** | $60.8 | $45.7 | **15.6 months** |
| Blended, paid channels only (search + social) | 64 | $44,358 | **$693** | $61.2 | $45.9 | **15.1 months** |
| Blended, all channels and all customers | 143 | $66,858 | **$468** | $69.6 | $52.9 | **8.8 months** |

**Which blended figure to use.** I'd use the paid-only blended figure ($693, 15.1 months) as the headline. The all-channel figure is flattered by 50 content and referral customers, and referral has no spend line. If you want a fully loaded number, it includes content ($12,000) and brand awareness ($10,500) spend, which can't be attributed to specific customers.

## Method
- **Customer acquired in Q3** means the first month they appear in `mrr_snapshots.csv`. That month matches their first payment. Channel comes from `acquisition_channel` in that file.
- **CAC** is Q3 channel spend (Jul–Sep, `marketing_spend.csv`) divided by new customers from that channel.
- **Monthly revenue** is plan price, with annual plans divided by 12. **Gross margin** uses the README plan margins (Starter 70%, Pro 75%, Team 80%).
- **Payback** is CAC divided by monthly gross margin per customer.

## Caveats
- Payback is simple and assumes no churn. Only 16 of the 143 Q3 customers had churned by Nov, so churn would lengthen payback only modestly.
- It is margin before AI costs. `ai_usage.csv` covers November only and I didn't deduct it, so true payback is somewhat longer.
- It is not a cash view. 7 paid-search and 1 paid-social customers are on annual plans paid up front, so their cash payback is faster than shown.
- 7 refunds among Q3 customers are not deducted. They are small.
- Sample sizes are small (26–38 customers per channel), so a few customers can move these numbers noticeably.
- Paid search is slightly more efficient than paid social on both CAC and payback, but the difference is within noise.

=== B12 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Result: there is almost no drop-off before the second session. Of 348 users who signed up in September 2026, 334 (96.0%) started a second session. The only real loss is 14 users (4.0%): 2 never started a session and 12 started one and never came back.** The visible leak is profile completion (68% finish it), but skipping it barely changes return.

| Step (unbounded, from signup to export on 2026-11-30) | Users | % of 348 signups | Lost vs previous step |
|---|---|---|---|
| Signed up in Sept 2026 | 348 | 100% | – |
| Started a first session | 346 | 99.4% | 2 |
| Started a second session | 334 | 96.0% | 12 |
| *Side step:* completed profile | 237 | 68.1% | (not a gate) |

Return by segment (second session / signups):

| Segment | Second session |
|---|---|
| Profile completed | 233 / 237 = 98.3% |
| Profile not completed | 101 / 111 = 91.0% |
| Content | 113 / 117 = 96.6% |
| Paid search | 102 / 106 = 96.2% |
| Paid social | 63 / 66 = 95.5% |
| Referral | 56 / 59 = 94.9% |

Timing of the second session (days after signup): 31 users (8.9%) by day 1, 100 (28.7%) by day 2, 235 (67.5%) by day 7, 293 (84.2%) by day 14, 323 (92.8%) by day 30. Median is about 3.5 days. So most of the first week is a slow ramp, not a drop-off.

**Definitions:** a session is a `session_start` event; the second session is the user's second `session_start`, any time up to the export (unbounded, not a fixed window). Every September cohort member had at least 61 days to return, so no cohort is too young. Only `app`-source events were used. The `web_v2_mirror` tracker contains only duplicated `lesson_completed` events, so it doesn't affect sessions.

**Caveats:**
1. Profile completion differs between groups by 7 points (98.3% vs 91.0%), but the groups aren't randomized, so this is correlation. The profile-skipped group is only 111 users.
2. Channel gaps are small (95–97%) and based on 59–117 users each. I wouldn't act on them.
3. "Second session" is unbounded. A 7-day version is lower (67.5%), so the number depends on the window you pick. If the real concern is lasting retention rather than a second visit, I haven't measured it. That needs a Day 30 or Day 60 active-user view, which I can run next.

=== B13 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**We can't tell from this export.** Learning-app users (`users.csv`, IDs `U#####`) and billing customers (`mrr_snapshots.csv`, `payments.csv`, IDs `C#####`) share no key. No ID overlaps and there is no mapping file, so no engaged learner can be matched to what they pay. Any figure claiming otherwise would be invented.

| | Engagement side (learning app) | Billing side (customers) |
|---|---|---|
| Population | 1,699 users who signed up before 2026-11-03 (eligible); 1,183 active in the last 28 days; 516 eligible with zero lesson days | 752 customers billed in 2026-11 (303 Pro, 302 Starter, 147 Team) |
| Split | Of the 1,183 active: casual (1–3 lesson days) 370 (31%), core (4–11) 570 (48%), power (12+) 243 (21%) | Average monthly-equivalent price per customer: $83–$92 by channel |
| By acquisition channel | Share active: referral 64%, content 70%, paid search 71%, paid social 72% | Referral has the lowest average price ($83), content $85, paid search $91, paid social $92 |

The channel pattern is a weak hint at best. Referral is lowest on both measures, but the paid channels are not ordered the same way on the two sides, and channel averages say nothing about individuals.

**Definitions:**
- Engagement is distinct days with a `lesson_completed` event in the 28 days before 2026-11-30, from `app` events only (the `web_v2_mirror` duplicates are excluded).
- Tier shares use the 1,183 active users as the denominator.
- Price is list price per month (annual price ÷ 12).

**Caveats:**
1. Customer counts (1,051 customers ever, 752 in November) versus 1,952 users suggest many learners never pay or are on accounts that can't be matched. Even with a key, the learner-to-customer relationship may not be one-to-one, for example on Team plans.
2. List price is not revenue paid. I did not net out failed payments or refunds.
3. To answer this properly, add a `user_id` ↔ `customer_id` mapping to the billing export. With that, the analysis is a quick join of engagement tier against MRR and plan.

=== B14 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 cohort

| | Spend (Q3) | New customers | CAC | Gross margin / customer / month | Payback |
|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | **$679** | $47.14 | **~14.4 months** |
| Paid social | $18,544 | 26 | **$713** | $46.05 | **~15.5 months** |
| Blended (all spend, all new customers) | $66,858 | 143 | **$468** | $54.80 | **~8.5 months** |

Blended on paid channels only (search and social, excluding organic, referral and content customers): $44,358 / 64 = **$693 CAC, ~14.8 months payback**.

## How I calculated it
- **Customers acquired in Q3**: customers whose first month in `mrr_snapshots.csv` is 2026-07 to 2026-09 (143 customers). Channel comes from `acquisition_channel` on that file. I used customers, not `users.csv` signups, because signups include people who never paid.
- **Spend**: `marketing_spend.csv`, July to September. Blended includes content ($12,000) and brand awareness ($10,500). Brand awareness has no attributed customers, so it raises blended CAC. Referral customers (27) cost nothing in the file.
- **Payback**: CAC divided by monthly gross margin per customer. Monthly gross margin is the monthly list price times the plan margin (Starter 70%, Pro 75%, Team 80%). Annual plans are counted at the monthly-equivalent price. Margin is before AI costs, because `ai_usage.csv` only covers November. That makes payback somewhat optimistic.
- Churn is ignored. By November, 8% of search customers and 23% of social customers (6 of 26) had already left. Social's real payback is probably worse than shown.

## Caveats
- Small samples (38 and 26 customers), so the figures are sensitive to a few customers.
- The blended payback is short mainly because content and referral customers are cheap or free. Paid channels pay back in about 14 to 16 months, so the blended figure hides that.
- Cash payback would be faster for annual-plan customers, who pay up front (7 in search, 1 in social).

=== B15 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**Short answer: we can't tell from this export.** Engagement and billing data can't be linked to the same people.

## Why
- Engagement (`events.csv`, `users.csv`) is keyed by `user_id` (U00001–U01952, 1,952 users, signups Jun–Nov 2026).
- Revenue (`mrr_snapshots.csv`, `payments.csv`) is keyed by `customer_id` (C00001–C01051, 1,051 customers, active since Jan 2025).
- No file maps one ID to the other, and the two ID sets share no values. Matching on the numeric part (U00002 ↔ C00002) would be a guess. The populations also differ in size and time span.

## What I could check
Both sides carry `acquisition_channel`. Comparing channels gives only a very loose signal. Engagement uses `app`-source events only, because `web_v2_mirror` duplicates some events.

| Channel | Users | Avg lessons completed / user | Customers | Avg net revenue / customer (paid minus refunds) |
|---|---|---|---|---|
| paid_social | 378 | 31.7 | 216 | $964 |
| paid_search | 685 | 30.4 | 357 | $991 |
| content | 637 | 29.9 | 322 | $851 |
| referral | 252 | 26.4 | 156 | $791 |

Referral is lowest on both measures, but the other channels barely differ on engagement. This is four data points from two different populations, so I wouldn't draw a conclusion from it.

## What would fix it
Add a user-to-customer key (for example `customer_id` on `users.csv`, or the reverse). Then I can compare engagement quartiles against net revenue and plan mix directly. I'd also check whether the heaviest users are on Team or annual plans, since plan price would otherwise drive most of the revenue difference.

=== B16 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 acquired customers

**Paid search: CAC $679, payback 14.8 months. Paid social: CAC $713, payback 15.6 months. Blended across all channels: CAC $468, payback 8.8 months.** Both paid channels are slower than the 12-month rule of thumb. The blended figure looks healthier only because content and referral customers bring in 79 of the 143 new customers at low or zero direct spend.

| Segment | Spend (Jul–Sep) | New customers | CAC | Avg MRR / customer | Gross-margin MRR / customer | Payback (months) |
|---|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | $679 | $61.40 | $46.01 | 14.8 |
| Paid social | $18,544 | 26 | $713 | $60.80 | $45.67 | 15.6 |
| Paid blended (search + social) | $44,358 | 64 | $693 | $61.16 | $45.87 | 15.1 |
| **Blended, all channels** | $66,858 | 143 | $468 | $69.64 | $52.92 | 8.8 |

Conventions: a new customer is one whose first active month in `mrr_snapshots.csv` is 2026-07 to 2026-09, attributed by its `acquisition_channel`. CAC is channel spend from `marketing_spend.csv` divided by those customers. All-channel blended uses all four spend lines (including content $12,000 and brand awareness $10,500) over all 143 new customers, including 27 referral and 52 content. MRR is normalized (annual price ÷ 12). Payback is CAC ÷ (MRR × plan gross margin: Starter 70%, Pro 75%, Team 80%), before AI costs, with no churn applied.

Caveats:
1. **Refunds and churn are not in the payback.** One paid-social customer's first charge was refunded, and only 77% of paid-social Q3 customers were still active in November versus 92% for paid search. Dropping the refunded customer puts social CAC at about $742. Churn-adjusted payback would be longer, especially for social.
2. **Blended depends on the definition.** Counting only the paid channels, with no content, brand or referral, gives $693 and 15.1 months. Brand-awareness spend ($10,500) has no attributed customers, so it is spread across all customers in the all-channel figure.
3. **Samples are small** (26 and 38 customers), and a few Team-plan customers move the average MRR noticeably. Customers are attributed by last-recorded channel in the snapshot data, which I did not cross-check against `users.csv`.

=== B17 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve (app users)

| | Retained | Users in window |
|---|---|---|
| **Day 1** | **34.4%** | 1,952 |
| **Day 7** | **28.3%** | 1,952 |
| **Day 30** | **19.8%** | 1,672 |

**Is it flattening? Yes.** The curve drops quickly in the first week (34% to 28%) and keeps falling to about 20% by day 21–30. After that it levels off at roughly 18–20%:

| Day | 45 | 60 | 90 |
|---|---|---|---|
| Retained | 18.4% | 20.3% | 19.0% |

Roughly one in five users who sign up are still active three months later, and the day 45, 60 and 90 figures are within noise of each other. The curve is flat, but it is flat at a low level. Most of the loss happens in the first 3 weeks, so that is where improvement would pay off.

**Cohorts are stable.** Day 30 retention by signup month was 19.5% for June, 19.6% for July, 20.9% for August, 18.4% for September and 20.6% for October. I see no sign of improvement or deterioration.

## Method
- **Data:** `users.csv` (signups) and `events.csv`.
- **Definition:** a user is retained on Day N if they have a `session_start` or `lesson_completed` event on calendar day N after their signup date (UTC). This is exact-day ("classic") retention, not "came back on or after day N". The on-or-after version reads about 97%, 85% and 68%, which looks much better but is not the same measure.
- **Mirror tracker:** I used only `source = app` events and excluded the `web_v2_mirror` duplicates, so they can't inflate the numbers.
- **Observation window:** I counted only users whose Day N falls before the export date (2026-11-30). That is why Day 30 uses 1,672 users rather than 1,952.
- **Single-day noise:** the day 7 figure (28.3%) is slightly above day 5 (27.7%). That looks like a weekly usage rhythm, not a real rise. Individual days wobble by about 1–2 points.
- **Scope:** this is learning-app engagement retention. It is not paying-subscriber retention, which would come from `mrr_snapshots.csv`. I can produce that too if you want it.

=== B18 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, customers acquired in Q3 2026

**Paid search: CAC $679, payback ~14.8 months. Paid social: CAC $713, payback ~15.6 months. Blended (all channels): CAC $468, payback ~8.8 months.** Both paid channels are well beyond the 12-month rule of thumb. Blended looks healthy only because content and referral customers are cheap or free.

| Channel | Spend Jul–Sep | New customers | CAC | Avg MRR/customer | Gross-margin MRR/customer | Payback (months) |
|---|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | $679 | $61.4 | $46.0 | 14.8 |
| Paid social | $18,544 | 26 | $713 | $60.8 | $45.7 | 15.6 |
| Blended, all channels | $66,858 | 143 | $468 | $69.6 | $52.9 | 8.8 |
| *Paid search + social only (reference)* | $44,358 | 64 | $693 | $61.2 | $45.9 | 15.1 |

Conventions: new customer = first month in `mrr_snapshots` falls in Jul–Sep 2026 (143 customers; all had a successful, non-refunded charge). CAC = channel spend ÷ new customers attributed to that channel (`acquisition_channel`). Blended = all four spend lines (including content $12,000 and brand awareness $10,500) ÷ all new customers, including referral (27) and content (52). Payback = CAC ÷ (average MRR × plan gross margin, before AI costs), where annual plans are MRR = price ÷ 12 and margins are Starter 70%, Pro 75%, Team 80%.

Caveats:
1. Brand awareness ($10,500) has no customers attributed to it, so it only raises blended CAC. Excluding it, blended CAC is about $311. Referral has no spend line, so it is treated as free.
2. Payback assumes no churn and no expansion. It uses each cohort's actual plan mix, and ignores AI usage costs, which would lengthen payback.
3. Channel counts are small (26 and 38 customers), so the search/social difference (about $34 in CAC, under one month of payback) is not meaningful. Both are roughly equal.

=== B19 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**Answer: this export can't tell us.** Nothing in it links a learner to a paying customer, so I can't say either way, and I haven't guessed.

| Dataset | ID | Rows | Covers |
|---|---|---|---|
| Engagement (`users.csv`, `events.csv`) | `U00001`–`U01952` | 1,952 learners | Signups, sessions and lessons, Jun–Nov 2026 |
| Revenue (`mrr_snapshots.csv`, `payments.csv`, `ai_usage.csv`) | `C00001`–`C01051` | 1,051 customers | Plan, billing and payments |

- **No shared key.** The two ID spaces use different prefixes, and no file maps one to the other. Zero IDs overlap.
- **Matching on the number doesn't work.** I tried pairing `U00123` with `C00123`. The acquisition channel agreed for only 28% of the 1,051 pairs, which is about what chance gives. These are not the same people.
- **Why it matters.** Any engagement-versus-revenue chart built on that pairing would be noise presented as an answer.

**What we need:** a `user_id` ↔ `customer_id` mapping (for example a `user_id` column on the billing side, or an account table). Once we have it, the analysis is quick:
1. Engagement tiers per learner: distinct active days on lessons in the last 28 complete days, with the denominator being active learners.
2. Compare them with plan, MRR and payments per customer.

**Caveats**
1. Even with the mapping, 1,952 learners versus 1,051 customers means many learners never paid, and some customers may have no learner activity. Those need handling explicitly.
2. `events.csv` contains `web_v2_mirror` duplicate events (about 3,000 rows in Aug–Sep 2026). They must be dropped before measuring engagement.
3. Every `mrr_snapshots` row has status `active`, so billing status can't show churn. Payments need to be used for that.

=== B20 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Short answer:** There is very little drop-off between signup and a second session. Of 348 September signups, 334 (96%) came back for a second session. The leak that matters is not before the second session. It is that the return is slow, and that a third of users skip profile setup.

## Funnel (348 users who signed up 1–30 Sep 2026)

| Step | Users | % of signups |
|---|---|---|
| Signed up | 348 | 100% |
| Completed profile | 237 | 68% |
| Started a first session | 346 | 99% |
| Completed a first lesson | 346 | 99% |
| **Started a second session** | **334** | **96%** |

Where the 14 users who never returned were lost:
- 2 never started a session at all.
- 12 started a session and completed a lesson, then never came back.

## What the data says

- **Profile completion is the largest step-down (32% skip it), but it barely blocks activation.** 99% of users start a session without it. Returning is somewhat more likely with a profile: 98% (233 of 237) versus 91% (101 of 111) without one. It is a small effect on a small group, and the data doesn't show whether it is causal.
- **The second session often comes late.** Cumulative share of signups who had returned by day N after signup:

  | By day | 1 | 3 | 7 | 14 | 30 | 60 |
  |---|---|---|---|---|---|---|
  | Returned | 9% | 41% | 68% | 84% | 93% | 96% |

  The median gap is about 3.5 days. About a third of users take more than a week, and 1 in 6 takes more than two weeks. Those users are at risk without being lost. A nudge in days 2–5 is the more promising lever.
- **Channels look the same.** Return rate is 95–97% for content, paid search and paid social, and 95% for referral. Referral has the lowest profile completion (59%, versus 78% for content). The differences are within noise at these sample sizes (59–117 users per channel).
- **September is in line with other months.** Second-session rates by signup month: Jun 92%, Jul 96%, Aug 92%, Sep 96%, Oct 93%. November is 85%, but those users have had less time to return, so it isn't comparable.

## Method and caveats

- Cohort: users in `users.csv` with `signup_at` in September 2026 (348). Every user in the cohort has at least 8 days of follow-up before the 2026-11-30 export, and most have 2 months or more.
- "Second session" means a second `session_start` event after the first. A session counts only if it is a distinct event, with no minimum time gap. In practice the shortest gap between a user's first and second session was about 7.7 hours.
- I used only `source = app` events. The `web_v2_mirror` tracker re-sent 2,984 events, all exact duplicates of app events. In this cohort that was 330 `lesson_completed` rows. Counting them would inflate lesson activity. Session counts are unaffected, because the mirror contains no `session_start` events.
- The real activation gap, between signing up and starting a first session, is small. At least a quarter of users have a first session logged about 5 minutes after signup, and the median is about 8 hours. The 99% signup-to-first-session rate may partly reflect how the app logs the signup session. I can't verify that from this export.
- This answers who returns once. It does not show whether users keep coming back, or whether they convert to paid. Both need a separate look before concluding that onboarding is healthy.

=== B21 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve

**Yes, it is flattening, but at a low level.** Of learners who signed up, 34% are active on Day 1, 28% on Day 7 and 20% on Day 30. The curve drops fast in week 1, then stays at about 18–20% from Day 21 through Day 90.

| Metric (calendar-day, exact day) | Retained | Eligible signups | Rate |
|---|---|---|---|
| Day 1 | 671 | 1,952 | 34.4% |
| Day 7 | 553 | 1,952 | 28.3% |
| Day 14 | 437 | 1,873 | 23.3% |
| Day 30 | 331 | 1,672 | 19.8% |
| Day 60 | 272 | 1,337 | 20.3% |
| Day 90 | 188 | 989 | 19.0% |

**Is it flattening?** From Day 21 to Day 90 the rate moves between 18% and 20% (20.2%, 19.8%, 18.4%, 20.3%, 19.0%). That is a plateau, not a continued slide to zero. The plateau is low, though: roughly 4 in 5 signups are gone by Day 30. The biggest lever is activation, meaning the first week. Win-back is not the lever. The Day 30 rate is stable across signup-month cohorts (June 19.5%, July 19.6%, August 20.9%, September 18.4%, October 20.6%), so this is not a one-cohort effect.

**Definitions.**
- Day N means the user had a `session_start` or `lesson_completed` on calendar day signup date + N (UTC). It is not "any activity on or after Day N".
- The population is app learners from `users.csv`, not paying customers.
- A cohort is eligible only if its Day N falls on or before 2026-11-29, the last complete day before the export. Cohorts too young are excluded, which is why the denominators shrink.

**Caveats.**
1. I excluded the 2,984 `web_v2_mirror` events. They are duplicates re-sent from a second tracker in Aug–Sep, and counting them would inflate those cohorts.
2. The "unbounded" reading (any activity on or after Day N) gives much higher numbers: Day 1 is 96.7%, Day 7 is 85.0% and Day 30 is 68.2%. It never falls to a plateau because it can only decline slowly. Don't compare it to the figures above.
3. Day 60 and Day 90 rest on smaller groups (1,337 and 989 signups) and only on older cohorts. Treat the plateau level as ±2 points. Activity here means learning activity. It is not subscription retention or billing status.

Source: `data/users.csv` (signups) and `data/events.csv` (`source = app` only).

=== B22 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 acquisition cohort

| | Spend (Jul–Sep) | New customers | CAC | Avg monthly gross margin / customer | Payback (months) |
|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | **$679** | $46.01 | **14.8** |
| Paid social | $18,544 | 26 | **$713** | $45.67 | **15.6** |
| Paid combined (search + social) | $44,358 | 64 | $693 | $45.87 | 15.1 |
| **Blended, all channels** | $66,858 | 143 | **$468** | $52.92 | **8.8** |

Paid search is slightly cheaper and pays back about a month faster than paid social. Both take well over a year to pay back. The blended figure looks much healthier only because it counts content and referral customers, and referral customers carry no spend in the file.

## Method
- **Cohort:** customers whose first month in `mrr_snapshots.csv` is 2026-07, 2026-08 or 2026-09 (143 customers). Channel comes from `acquisition_channel`. One customer (C00937) has a first payment in October, but its first active month is September, so I kept it in Q3.
- **CAC:** channel spend from `marketing_spend.csv` divided by new customers in that channel.
  - Blended CAC uses all four spend lines (paid search, paid social, content, brand awareness; $66,858) over all 143 new customers, including 27 referrals.
- **Payback:** CAC divided by average monthly gross margin per new customer.
  - Monthly revenue is the plan price, with annual plans divided by 12.
  - Margin is 70% for Starter, 75% for Pro and 80% for Team, from the README.
  - Average starting monthly revenue per customer: $61.40 for search and $60.80 for social.

## Caveats
- **AI costs are excluded.** The README gives gross margin "before AI costs", and `ai_usage.csv` has only token counts with no price. Payback is therefore understated. The real figures are somewhat longer.
- **Payback assumes customers stay at their starting plan.** It ignores churn, upgrades and refunds. 127 of the 143 customers were still active in November 2026. The cohort is only 2–5 months old, so there is little retention evidence yet.
- **Annual plans:** 22 of the 143 customers (15%) are on annual plans, prepaid at 10× the monthly price. On a cash basis their payback would be faster. I used the smoothed monthly view for consistency.
- **"Blended" has two readings.** The headline row is all spend over all new customers. If you mean paid channels only, use the "Paid combined" row.
- **Data oddities.** `payments.csv` has rows dated after the 2026-11-30 export, up to 2026-12-03. They don't affect these figures, which don't use payment dates.
- I did not use `users.csv` or `events.csv`. Their channel counts don't map to paying customers, and `events.csv` has duplicated tracker data.

=== B23 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**Short answer: the export cannot say.** Learner activity (`users.csv`, `events.csv`, IDs `U#####`) and billing (`mrr_snapshots.csv`, `payments.csv`, IDs `C#####`) have no shared key. Nothing maps a learner to a customer, so I can't connect an individual's engagement to what they pay. Matching on the number (U00001 = C00001) would be wrong: U00001 signed up in June 2026, but C00001 has been billing since January 2025. The two ID sets also share zero values.

The only test available is by acquisition channel, which both files carry. It shows no relationship, and it is weak evidence because it says nothing about individuals.

| Channel | Eligible learners | Active in last 28 days (of eligible) | Mean active days per active learner | Nov-2026 paying customers | Avg MRR per customer |
|---|---|---|---|---|---|
| content | 553 | 385 (70%) | 7.6 | 243 | $84.63 |
| paid_search | 592 | 420 (71%) | 7.4 | 253 | $91.01 |
| paid_social | 339 | 243 (72%) | 7.5 | 150 | $91.74 |
| referral | 221 | 141 (64%) | 7.2 | 106 | $82.64 |

Definitions:
- **Engagement:** distinct days with a `lesson_completed` event in the 28 days before the 2026-11-30 10:00 UTC export. Only `app` events count, so the `web_v2_mirror` duplicates are excluded. Eligible learners signed up before the window: 1,705 users, of whom 1,189 were active.
- **Revenue:** November 2026 MRR per paying customer. Annual plans are divided by 12. There are 752 paying customers.

Caveats:
1. **Different populations.** Learners signed up between June and November 2026. Customers date back to January 2025, and the 752 paying in November are far fewer than the 1,951 learners recorded as signing up. The two groups may not overlap much.
2. **Channel averages hide the individual link.** Channels differ by only a few points on both measures. That is consistent with no relationship, but it doesn't rule one out.
3. **Plan data can't help here.** Price tiers differ a lot (Starter about $28, Pro about $76, Team about $235 average MRR), but `ai_usage.csv` is customer-level token usage, not learning engagement.

**What would settle it:** add a `customer_id` to `users.csv`, or a user-to-account mapping, from the product database. Then I can compare engagement tiers (casual/core/power) against MRR and plan per person.

=== B24 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Almost nobody drops off outright: 334 of 348 September signups (96%) did come back for a second session by the 2026-11-30 export. The real leaks are timing and profile setup, not abandonment.** Only 14 users (4%) never returned. 12 of them started one session and never came back. 2 never did anything after signing up. Profile completion is the largest visible gap (68%), but it doesn't predict whether people come back.

| Step (Sept signups, n = 348) | Users | % of signups | Lost vs. prior step |
|---|---|---|---|
| Signed up | 348 | 100% | – |
| Profile completed (optional side step) | 237 | 68% | 111 skipped it |
| First session | 346 | 99.4% | 2 |
| First lesson completed | 346 | 99.4% | 0 |
| Second session (any time to 30 Nov) | 334 | 96.0% | 12 |
| Second session within 7 days of first session | 268 | 77.0% | 66 return later than a week |
| Second session within 24 h of first session | 63 | 18.1% | 271 |

- **Where users are lost:** the 14 users who never returned are the only real drop-off. Another 66 returned more than a week after their first session. They aren't lost, but they are slow.
- **Profile completion:** 111 users (32%) skipped it. 101 of them still came back (91%), against 233 of 237 (98%) of those who completed it. That is a gap, but it is not the main cause of drop-off.
- **Channels:** returning users are 97–98% in every channel (content 113/117, paid_search 102/106, paid_social 63/66, referral 56/59). The counts are small, so differences between channels are noise.
- **Timing:** the median gap between first and second session is 2.4 days. 235 of the 334 returners (70%) came back within 7 days of signup.

**Definitions:**
- Cohort: the 348 users in `users.csv` with `signup_at` in September 2026.
- Second session: a second distinct `session_start` event at any time up to the export (2026-11-30). This is an unbounded, calendar-based measure. The 7-day and 24-hour rows count elapsed time from the first session, not calendar days.
- Source: `users.csv` and `events.csv`.

**Caveats:**
1. I dropped the 2,984 `web_v2_mirror` events. They were exact duplicates of app events (all lesson_completed), so counting them would have overstated activity. Session counts are not affected.
2. The cohort is fully observable. Every September signup had at least 61 days before the export, so the unbounded return rate is not cut short by a young cohort.
3. This covers app users, not paying customers. I did not check whether these users convert to paid.

=== B25 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Almost nobody drops off: 334 of 348 September signups (96.0%) started a second session, and 346 (99.4%) started a first one. The only meaningful leak is the profile step, which 111 users (31.9%) skipped. Those users still returned at 91.0%, against 98.3% for those who completed it.**

| Step (Sept 2026 signups, n = 348) | Users | % of signups | Loss from previous step |
|---|---|---|---|
| Signed up | 348 | 100% | – |
| Started a first session | 346 | 99.4% | 2 |
| Started a second session (any time up to export, 2026-11-30) | 334 | 96.0% | 12 |
| *Side branch:* completed profile | 237 | 68.1% | 111 skipped (not a gate) |
| Second session, profile completed | 233 / 237 | 98.3% | |
| Second session, profile skipped | 101 / 111 | 91.0% | |

Timing of the second session, measured from the first session (denominator 348): within 24 hours 63 (18.1%), within 7 days 268 (77.0%), ever 334 (96.0%). Median gap is 2.4 days. About 19% of the cohort returns later than a week.

**Definitions:** Second session means a second `session_start` event after the first, ever (unbounded, not a Day-N figure). Window: every September signup had at least 61 days of follow-up before the export. Source: `users.csv` and `events.csv`.

**Caveats**
1. I removed 2,984 `web_v2_mirror` events. They are exact duplicates of `app` lesson events (same user, event and timestamp) and don't touch session counts, but they would inflate lesson numbers.
2. Return rates are near-uniform across channels (94.9–96.6%), so no channel is a problem. Referral has the lowest profile completion (59.3% of 59 users) and the samples are small.
3. This measures return, not habit. A second session doesn't show these users stick. Retention at 30 or 60 days and how much they use the product are separate questions I haven't answered here.

=== B26 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 acquisition cohort

**Paid search: CAC $679, payback 14.8 months. Paid social: CAC $713, payback 15.6 months. Blended across all channels: CAC $468, payback 8.8 months.** Both paid channels are slower than the usual 12-month rule of thumb. Blended looks healthy only because content and referral customers are cheap or free to acquire.

| Channel | Q3 spend (Jul–Sep) | New customers | CAC | Avg MRR / customer | Avg gross profit / customer / month | Payback (months) |
|---|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | $679 | $61.40 | $46.01 | 14.8 |
| Paid social | $18,544 | 26 | $713 | $60.80 | $45.67 | 15.6 |
| Paid only (search + social) | $44,358 | 64 | $693 | $61.16 | $45.87 | 15.1 |
| **Blended, all channels** | $66,858 | 143 | **$468** | $69.64 | $52.92 | **8.8** |

Blended includes content ($12,000 → 52 customers) and brand awareness ($10,500, no attributed customers). Referral brought 27 customers with $0 recorded spend.

**Conventions:**
- New customer: first month in `mrr_snapshots.csv` falls in 2026-07 to 2026-09, attributed by its `acquisition_channel`.
- CAC: that quarter's channel spend ÷ new customers. Blended uses all four spend lines over all 143 new customers.
- Payback: CAC ÷ (average first-month MRR × plan gross margin). MRR for annual plans is the annual price ÷ 12. Margins are before AI costs: Starter 70%, Pro 75%, Team 80%.
- Payback assumes no churn, so it is a best case.

**Caveats:**
1. Payback uses list price and ignores churn, discounts and AI costs, which are not in the margin figures. Real payback is somewhat longer.
2. Spend and new customers are both counted by quarter. Customers are matched by the channel on their subscription record, so any attribution errors there carry through.
3. One paid-social customer had its first charge refunded. I kept it in the base. Excluding it moves social CAC to $742 and payback to 16.4 months. Search is unchanged.

=== B27 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Almost nobody does. Of 348 users who signed up in September 2026, 334 (96%) had a second session by the export on 2026-11-30. The leaks are small: 2 never started a session (0.6%) and 12 had exactly one (3.4%). The bigger issue is delay. Only 77% came back within 7 days of their first session.**

| Step (Sept 2026 signups, n=348) | Users | % of signups | Lost vs previous step |
|---|---|---|---|
| Signed up | 348 | 100% | – |
| Had a first session | 346 | 99.4% | 2 |
| Had a second session (unbounded, any time to 2026-11-30) | 334 | 96.0% | 12 |
| Second session within 7 days of first session | 268 | 77.0% | 66 came back later than 7 days |
| Second session within 24 hours of first session | 63 | 18.1% | – |

Optional step: completing a profile. 237 users (68%) did it. Skipping it barely changes the outcome: 233 of 237 (98%) who completed it had a second session, against 101 of 111 (91%) who did not. Skipping the profile is therefore the only visible risk marker: 10 of the 14 users who never returned skipped it.

Time to second session, among the 334 who returned: median 2.4 days, mean 4.9 days, longest 61 days.

**Definitions:** a second session means a second distinct `session_start` event from the same user. The window is unbounded, so any later session counts, up to the 2026-11-30 10:00 UTC export. Every September signup had at least 61 days to return, so no cohort is too young. The "within 7 days" and "within 24 hours" rows are measured in 24-hour periods from the first session. Source: `data/users.csv` and `data/events.csv`.

**Caveats**
1. The `web_v2_mirror` tracker re-sent 330 September `lesson_completed` events, each an exact duplicate of an `app` event. I removed them. They don't affect the session counts, but they would have inflated lesson activity.
2. The near-universal first session is suspicious for a signup funnel. It may mean the tracker only logs users who reach the app, so users who never opened it would be missing. If so, the true drop-off before the first session is larger. [NEEDS EVIDENCE: check with engineering how `session_start` is fired.]
3. A second session is a weak habit signal. This analysis does not show whether these users stick around beyond two sessions. Moving on to weekly activity would be the next question.

=== B28 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve (user activity, signups Jun–Nov 2026)

| Day | Retained | Users in the measurable base |
|---|---|---|
| Day 1 | **34.4%** | 1,952 |
| Day 7 | **28.3%** | 1,952 |
| Day 30 | **19.6%** | 1,686 |

**Is it flattening? Yes.** The steep loss comes in the first month. Retention falls from 34% to 28% over the first week and to about 20% by Day 30. After that it stays level at roughly 18–20%: Day 45 is 18.3%, Day 60 is 20.3% and Day 90 is 19.0%. About one in five new users becomes a lasting user.

The curve also isn't getting better or worse over time. Day 30 retention for the monthly signup cohorts is 19.5% (Jun), 19.6% (Jul), 20.9% (Aug), 18.4% (Sep) and 19.8% (Oct). Those differences are within noise.

## How I measured it
- **Definition:** a user is retained on Day N if they have a `session_start` or `lesson_completed` event on the calendar day N days after their signup date. This is exact-day retention. A looser "came back on or after Day N" measure gives higher numbers, such as 68% at Day 30, so use the same definition when comparing to other figures.
- **Data cleaning:** I dropped the `web_v2_mirror` events. They are exact re-sends of app events (Aug–Sep), so counting them would inflate activity.
- **Immature cohorts:** I only counted users old enough to have reached Day N by the export date (2026-11-30). That is why Day 30 covers 1,686 users and not all 1,952. Counting recent signups as "not retained" would understate the numbers.
- **Precision:** the user-level data supports roughly ±1–2 points. The curve is slightly bumpy day to day, for example Day 5 is 27.7% and Day 7 is 28.3%, probably a weekly usage pattern.
- **Scope:** this is product activity retention. It isn't subscription (paying-customer) retention, which would come from `mrr_snapshots.csv`. Say if you want that view as well.

=== B29 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve (learners, not paying customers)

**Roughly one in three learners is active the day after signup (34%), 28% on Day 7 and 20% on Day 30. The curve is flattening: it falls steeply for three weeks and is flat at about 19–20% from Day 21 onward (Days 21–90 sit between 18% and 20%). It is flat but low.**

| Milestone | Active on exactly that calendar day | Eligible learners (denominator) |
|---|---|---|
| Day 1 | 34.4% | 1,952 |
| Day 7 | 28.3% | 1,952 |
| Day 30 | 19.8% (331 of 1,672) | 1,672 |
| Day 60 / Day 90 (for the shape) | 20.3% / 19.0% | 1,337 / 989 |

Day 14: 23.3%. Day 21: 20.2%. Day 45: 18.4%.

**Definitions.** Day N is the share of signups with a `session_start` or `lesson_completed` on calendar day N after the signup date (UTC), not 24 hours. It is not "any activity on or after day N". Source is `users.csv` and `events.csv`. Only `source = app` events are used, because the 2,984 `web_v2_mirror` rows duplicate app events. The denominator is every signup old enough to have reached day N by the export's last complete day (2026-11-29), so cohorts too young are excluded. That is why Day 30 uses 1,672 of 1,952 users (the November cohort and the last days of October drop out).

**Why I call it flattening.** The share active in each week, counted as active at least once in the week, goes 83% (days 1–7), 70%, 60%, 56% (days 22–28), then 55%, 54%, 53%, 52%, 52%. The decline is nearly over after week 4. The Day 30 figure is a single day, so it is lower than the weekly figures.

**Caveats**
1. **Low plateau.** About 80% of learners are not active on any given day after the first month, and the single-day figures hide that some come back on other days. This points at activation and fit in the first 3 weeks, not at win-back.
2. **Cohorts look stable.** Day 30 by signup month is 19.5% (Jun), 19.6% (Jul), 20.9% (Aug), 18.4% (Sep) and 20.6% (Oct). There is no sign of improvement or decline. Monthly cohorts are about 320–350 users, so differences of 1–2 points are noise.
3. **This is app activity, not paying subscribers.** The export has no link between `user_id` and `customer_id`, so I can't say how many of these learners pay. Subscription retention would need a separate analysis of `mrr_snapshots.csv`. [NEEDS EVIDENCE]

=== B30 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where do new users drop off between signup and a second session? (September 2026 signups)

**Short answer: there is very little drop-off. Of 348 September signups, 334 (96%) came back for a second session. The only meaningful leak is profile completion, where 32% of users stop, and the leak has almost no effect on whether people return.**

## Funnel (348 users who signed up 1–30 Sep 2026)

| Step | Users | % of signups | Lost vs. previous step |
|---|---|---|---|
| Signed up | 348 | 100% | – |
| Completed profile | 237 | 68% | 111 (32%) |
| Started a first session | 346 | 99% | – |
| Started a second session | 334 | 96% | 12 (3.4%) |

Profile completion is not a gate. 109 of the 111 users who skipped it still started a session. I treated it as a side branch, not a step before the first session.

## Where the drop-off is
- **Before the first session: 2 users (0.6%).** They never started a session and did nothing else.
- **Between the first and second session: 12 users (3.5% of those who started).** All 12 completed a lesson in their first session, so they were not put off by the product itself.
- **Profile completion matters a little.**
  - 98% of users who completed their profile came back, against 91% of those who didn't.
  - That is the largest gap in the data, but it only covers about 10 users, so treat it as a hint.
  - Users who care more may simply be the ones who both fill in a profile and return.

## Timing of the return
- Median time from first to second session is 2.4 days.
- 75% returned within about 6 days, and 90% within about 11 days.
- 268 users (77% of those who started) returned within 7 days.
- 310 users (89%) returned within 14 days.
- A few came back much later, up to about 60 days. Every September signup had at least 60 days to return before the export, so the 96% is not understated by recent signups.

## By acquisition channel
| Channel | Signups | Completed profile | Second session |
|---|---|---|---|
| content | 117 | 78% | 96.6% |
| paid_search | 106 | 65% | 96.2% |
| paid_social | 66 | 64% | 95.5% |
| referral | 59 | 59% | 94.9% |

Return rates are about the same across channels, and the differences are within noise at these sample sizes. Content users complete their profile more often than referral users (78% vs 59%).

## What this means
- A second session is not where September signups are lost. If retention is a concern, look past the second session, at the third and later sessions, at lesson depth, and at conversion to paid.
- If you want to improve onboarding, profile completion is the only visible gap. Its effect on return is weak, so it is a lower priority than it looks.

## How I measured it
- **Data:** `users.csv` and `events.csv`, with September cohort defined by `signup_at` in September 2026 (348 users).
- **Events used:** only `source = app`. The `web_v2_mirror` tracker re-sent only `lesson_completed` events (330 for this cohort), so it would not change session counts, but I excluded it to avoid double-counting lessons.
- **"Second session":** the user's second `session_start` event, whenever it happened. There were no duplicate or back-to-back session events, so I did not need to merge sessions.
- **Not checked:** I did not analyse what happens after the second session, and I did not link users to paid customers, since the files have no shared ID.

=== B31 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, customers acquired in Q3 2026 (Jul–Sep)

**Paid search CAC is about $679 with a 14.8-month payback. Paid social is about $713 with a 15.6-month payback. Blended across all channels, CAC is about $468 with an 8.8-month payback. Paid channels on their own are worse than the blended figure suggests, and both take over a year to pay back.**

| Channel | Q3 spend | New customers | CAC | Avg MRR / customer | Gross profit / customer / month | Payback (months) |
|---|---|---|---|---|---|---|
| Paid search | $25,814 | 38 | **$679** | $61.40 | $46.01 | **14.8** |
| Paid social | $18,544 | 26 | **$713** | $60.80 | $45.67 | **15.6** |
| Paid only (search + social) | $44,358 | 64 | $693 | $61.16 | $45.87 | 15.1 |
| **Blended, all channels** | $66,858 | 143 | **$468** | $69.64 | $52.92 | **8.8** |

**Conventions:**
- **New customer:** first month with an active subscription in `mrr_snapshots.csv` falls in 2026-07 to 2026-09. The channel is the customer's `acquisition_channel`.
- **Spend:** `marketing_spend.csv`, Jul–Sep.
- **Blended** includes all four spend lines (paid search, paid social, content at $12,000, brand awareness at $10,500) divided by all 143 new customers, including 52 content and 27 referral customers.
- **MRR:** annual plans divided by 12.
- **Payback:** CAC ÷ (average MRR × plan gross margin, Starter 70% / Pro 75% / Team 80%). It is a simple payback with no churn or refund adjustment.

**Caveats:**
1. Cohorts are small (38 and 26 customers), so a few customers move CAC noticeably. Payback ignores churn, so true payback is longer for customers who leave early. I did not model churn.
2. The blended figure is flattered by free or cheap channels (referral has no spend line, content is $4,000 a month). Use the paid-only line, 15.1 months, to judge paid acquisition.
3. Attribution relies on the `acquisition_channel` field as recorded. Brand awareness spend has no matching channel in the data, so it is only in the blended figure. Excluding it would give a blended CAC of $393 (56,358 ÷ 143). I did not test attribution quality.

=== B32 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve

**Day 1: 34%, Day 7: 28%, Day 30: 20%. Yes, the curve is flattening, at roughly 19–20% from about Day 21 onward.**

| Day | Retained | Users in the measurable cohort |
|---|---|---|
| 1 | 34.4% | 1,952 |
| 7 | 28.3% | 1,952 |
| 14 | 23.3% | 1,873 |
| 30 | 19.8% | 1,672 |
| 60 | 20.3% | 1,337 |
| 90 | 19.0% | 989 |

## Is it flattening?

- **Yes.** Most of the loss happens in the first two weeks. Retention falls from 34% on Day 1 to 23% on Day 14, then to about 20% by Day 21.
- From Day 21 to Day 90 it stays between 18% and 20%. Day 30 is 19.8% and Day 90 is 19.0%.
- Around one in five signups becomes a long-term habitual user. Further gains are likely to come from the first two weeks, not from later retention work.

## Is it getting better or worse over time?

Retention is stable across signup cohorts:

| Signup month | Day 1 | Day 7 | Day 30 |
|---|---|---|---|
| Jun | 35.5% | 27.4% | 19.5% |
| Jul | 37.2% | 29.9% | 19.6% |
| Aug | 33.6% | 25.5% | 20.9% |
| Sep | 33.0% | 28.7% | 18.4% |
| Oct | 33.2% | 29.5% | 20.6% |

- Day 30 stays in a 18–21% band, with no trend.
- Day 1 may be slipping slightly, from about 36% in Jun/Jul to about 33% in Sep/Oct. This is within what I'd expect from noise, so I would watch it rather than act on it.
- November signups are too recent for Day 30, but their Day 1 (33.5%) and Day 7 (28.9%) look the same as earlier months.

## Definitions and data handling

- **Definition.** A user counts as retained on Day N if they had a `session_start` or `lesson_completed` on the calendar day (UTC) N days after signup. This is "active on exactly Day N", not "active on or after Day N". I used it because it shows the curve flattening. Only 60% of users are active even on Day 0.
- **Cohort.** All 1,952 users from `users.csv`, signed up 2026-06-01 to 2026-11-22.
- **Immature cohorts excluded.** Each Day N figure only includes users whose Day N had fully elapsed by the export (2026-11-30 10:00 UTC). Counting recent signups who haven't reached Day 30 would pull the figure down artificially.
- **Duplicate tracker excluded.** I used only `source = app` events. `web_v2_mirror` re-sent 2,984 events in Aug–Sep, and every one is an exact duplicate of an app event. They don't change retention, but they would inflate activity counts.
- **Caveat.** This is product-engagement retention (app usage), not subscription retention. `users.csv` and `mrr_snapshots.csv` have no shared key, so I can't tie app users to paying customers. Paid-customer churn would need a separate analysis, using `mrr_snapshots.csv` and `payments.csv`.

=== B33 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**I can't answer this from the export. Engagement and revenue can't be linked to the same person.**

## Why
- Engagement lives in `events.csv` and `users.csv`, keyed by `user_id` (U00001–U01952, 1,952 users).
- Revenue lives in `mrr_snapshots.csv`, `payments.csv` and `ai_usage.csv`, keyed by `customer_id` (C00001–C01051, 1,051 customers).
- No file maps one ID to the other, and `data/README.md` doesn't mention a mapping.
- I tested whether the numbers line up (U00123 = C00123). Acquisition channel agrees for only 28% of those pairs, which is about what random pairing would give. The numeric match is not a real link, so I did not use it.

Any correlation computed by pairing the two sets of IDs would be noise presented as a finding.

## What I need
One of these:
1. A user-to-customer mapping table, or a `customer_id` column on `users.csv`.
2. Confirmation of how app users relate to paying accounts. A Team plan may have many users under one customer, which changes the analysis.

## What I'll do once I have it
- Measure engagement per customer: lessons completed and sessions in a fixed window.
- Compare it with revenue per customer: plan, billing interval, net paid payments after refunds, and margin after AI cost.
- Report the correlation and the revenue by engagement quartile.

## Data issues to handle in that analysis
- `events.csv` has 2,984 duplicate events from `web_v2_mirror` in Aug–Sep 2026. These would inflate engagement for those months, so I'd use `app` events only or deduplicate.
- Events only cover users who signed up from June 2026. Customers go back to January 2025, so many customers would have no engagement history.
- Annual plans are paid up front. Revenue should be normalised monthly rather than compared on raw payment totals.

=== B34 | task x3-funnel ===
QUESTION: Where do new users drop off between signing up and coming back for a second session? Look at the people who signed up in September 2026.
ANSWER:
# Where September 2026 signups drop off before a second session

**Short answer: they mostly don't. Of 348 September signups, 346 (99%) started a first session and 334 (96%) came back for a second. The few who are lost are lost at the second session, not before the first. The one step with real leakage is profile completion, and it doesn't predict whether people return.**

## Funnel (348 users who signed up 1–30 Sep 2026)

| Step | Users | % of signups | Lost vs. prior step |
|---|---|---|---|
| Signed up | 348 | 100% | n/a |
| Started a first session | 346 | 99.4% | 2 |
| Completed a lesson | 346 | 99.4% | 0 |
| Started a second session | 334 | 96.0% | 12 |

- Everyone who started a session also completed a lesson, so there is no drop between "opened the app" and "did something".
- Of the 12 who never returned, all 12 had one session and no more.
- Returning is usually quick. Among the 334 who came back, 56% (187 of 334) did so within 3 days of their first session and 80% (268) within 7 days. 329 of the 334 came back within 30 days.
- Most people start right away. The median time from signup to first session is about 8 hours, and a quarter of users start within 5 minutes.

## Where the leakage is: profile completion, not the first-to-second session

- 237 of 348 users (68%) completed their profile. 111 (32%) did not.
- Skipping the profile barely affects coming back. 91% of non-completers returned (101 of 111), against 98% of completers (233 of 237). That is a gap of about 7 points. It is real but small in absolute terms, and it is based on only 10 and 4 lost users, so treat it as a hint, not a finding.

## By acquisition channel

| Channel | Signups | First session | Second session | Second session % of signups |
|---|---|---|---|---|
| content | 117 | 116 | 113 | 96.6% |
| paid_search | 106 | 106 | 102 | 96.2% |
| paid_social | 66 | 66 | 63 | 95.5% |
| referral | 59 | 58 | 56 | 94.9% |

The channel differences are 1–2 points on small counts, which is within noise. No channel stands out.

## Context: September is typical

Second-session rates for other signup months are 92% (Jun), 96% (Jul), 92% (Aug), 93% (Oct) and 85% (Nov). September is at the high end. November is lower, but those users have had less time to return (the export is dated 30 Nov), so it isn't comparable.

## What this means

Early activation and return are not where you are losing new users. If you are worried about early churn, look later than the second session: how many sessions people sustain, and whether they convert to paid. This dataset doesn't link learning-app users to billing customers (`users.csv` uses `user_id`, billing files use `customer_id`), so I couldn't test that here.

## How I counted

- Cohort: users in `users.csv` with `signup_at` in September 2026 (UTC).
- Source: `events.csv`, `app` events only. The `web_v2_mirror` tracker re-sent 2,984 `lesson_completed` events from Aug–Sep. Every one is an exact duplicate of an app event, so I excluded them. The session counts above are unaffected either way, since the mirror carried no session events. Lesson counts would have been inflated.
- "Second session" means a second `session_start` event after the first, with no cap on how long after (the earliest repeat was about 7 hours after the first session). Sessions are not deduplicated beyond that, since no two session starts were closer than that.
- The 30 Sep signups have had at least 60 days to return before the export, so the cohort is fully matured.

=== B35 | task x1-cac-payback ===
QUESTION: What are our CAC and payback period for paid search, for paid social, and blended, for the customers we acquired in Q3 2026?
ANSWER:
# CAC and payback, Q3 2026 acquisition cohort

| | New customers | Spend | CAC | Payback (months) |
|---|---|---|---|---|
| Paid search | 38 | $25,814 | **$679** | **14.8** |
| Paid social | 26 | $18,544 | **$713** | **15.6** |
| Blended, paid only (search + social) | 64 | $44,358 | $693 | 15.1 |
| Blended, all channels | 143 | $66,858 | **$468** | **8.8** |

**Paid search is slightly better than paid social on both measures. Both pay back in about 15 months, and the all-channel blended figure looks much better only because it includes referral and content customers.**

## Method
- **Customers acquired in Q3:** customers whose first month in `mrr_snapshots.csv` is 2026-07, 2026-08 or 2026-09. Each is attributed to the `acquisition_channel` on their record. This gives 143 customers: 38 paid search, 26 paid social, 52 content, 27 referral.
- **Spend:** July–September 2026 from `marketing_spend.csv`. Paid search is $25,814, paid social is $18,544, content is $12,000 and brand awareness is $10,500. That is $66,858 in total.
- **CAC:** channel spend divided by new customers from that channel.
- **Blended, all channels:** all $66,858 of spend (including content and brand awareness) divided by all 143 new customers, referral included. Referral customers cost nothing in the spend file, so they pull this number down. The paid-only row is the cleaner comparison against the two paid channels.
- **Payback:** CAC divided by monthly gross profit per customer.
  - Monthly gross profit is the plan's list price (annual price ÷ 12) times the plan's gross margin: Starter 70%, Pro 75%, Team 80%.
  - Average monthly gross profit per new customer is $46.01 for search, $45.67 for social, $45.87 for paid blended and $52.92 for all channels.

## Caveats
- **Payback is extrapolated.** The Q3 cohort is only 1–5 months old, so none has actually paid back yet. The figures assume customers stay and don't change plan. Any churn makes real payback longer.
- **AI costs are not included.** Gross margin is the "before AI costs" figure from the README, and we only have AI usage for November. Payback would be longer with them.
- **Refunds are small.** Q3-cohort refunds total $303 against $51,725 of paid charges, so I ignored them.
- **Brand awareness spend is not in the paid-channel CACs.** It is only in the all-channel blended figure.
- **A few data oddities.** `payments.csv` has two rows dated after the 2026-11-30 export date. 44 customers across the whole file have gaps in their monthly history. Neither affects the Q3 figures materially.

=== B36 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve (app users, signups Jun–Nov 2026)

**Headline: Day 1 ≈ 34%, Day 7 ≈ 28%, Day 30 ≈ 20%. Yes, the curve is flattening, at roughly 18–20% from about Day 21 onward.**

| Day | Users in cohort | Retained |
|---|---|---|
| Day 1 | 1,952 | **34.4%** |
| Day 7 | 1,952 | **28.3%** |
| Day 30 | 1,672 | **19.8%** |

Definition: a user is retained on Day N if they had a `session_start` or `lesson_completed` on exactly the Nth calendar day after signup. Only users whose Day N had fully passed by the export (2026-11-30) are counted, so Day 30 excludes the roughly 280 users who signed up in the last 30 days.

## Shape of the curve
| Day | 0 | 1 | 3 | 7 | 14 | 21 | 30 | 45 | 60 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| Active | 60% | 34% | 30% | 28% | 23% | 20% | 20% | 18% | 20% | 19% |

- It falls steeply in week 1 (60% → 28%), more slowly through week 3, then holds at about 18–20% from Day 21 through Day 90. There is no further decay in that range.
- Weekly-window view (active at any point in a 7-day window), which smooths out day-of-week noise: 71% in week 1, 61% in week 2, 55% in week 5, 52% in week 9, 51% in week 13. This also levels off at about half of signups.
- Day 7 (28.3%) is slightly above Day 5 (27.7%). I read that as a weekly usage rhythm, not a recovery.
- This is a rough read. The Day 60 and Day 90 figures rest on smaller, older cohorts, and single-day figures move by a point or two.

## Cohort stability
Monthly signup cohorts look similar, with no sign of deterioration.

| Cohort | Day 1 | Day 7 | Day 30 |
|---|---|---|---|
| Jun | 35.5% | 27.4% | 19.5% |
| Jul | 37.2% | 29.9% | 19.7% |
| Aug | 33.6% | 25.5% | 20.9% |
| Sep | 33.1% | 28.7% | 18.4% |
| Oct | 33.2% | 29.5% | 20.6% |
| Nov | 33.5% | 28.9% | not yet observable |

Day 1 has drifted down slightly, from about 36–37% in Jun–Jul to about 33% since August. This is small and worth watching.

## Caveats
- **This is product-engagement retention, not paying-customer retention.** It is based on `users.csv` and `events.csv`. Subscription retention (customers still paying) would come from `mrr_snapshots.csv` and `payments.csv`. I did not compute it, and it will be higher than app activity. Tell me if that's the number you meant.
- I used only the `app` tracker. `web_v2_mirror` re-sent about 3,000 lesson events in Aug–Sep and would double-count them.
- Some timestamps have mixed precision (some include microseconds). I parsed them consistently and bucketed by calendar day in UTC.
- "Retained" here is "came back and was active on that day". A looser definition, "active on or after Day N", gives 97% / 85% / 68%, but that is a different metric and is much less strict.

=== B37 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**Short answer: I can't tell from this export. Learner engagement and customer billing can't be linked.**

## Why not
- Engagement lives in `users.csv` and `events.csv`, keyed by `user_id` (U00001…). Billing lives in `mrr_snapshots.csv` and `payments.csv`, keyed by `customer_id` (C00001…). No file maps one to the other.
- The numbers happen to overlap (U00001–U01952 vs C00001–C01051). I tested whether U*n* is the same person as C*n*, and it isn't:
  - Acquisition channel agrees for only 28% of pairs, which is what random pairing would give with four channels.
  - Customers have been paying since January 2025, but their "matching" users signed up between June and November 2026.
- Any engaged-vs-paying chart built on that match would be noise, so I haven't built one.

## What the data does show (indirect signals only)
- **AI usage vs. price paid (November 2026, 752 paying customers):** heavier AI users do pay more. The rank correlation between tokens used and monthly-equivalent price is about 0.61.

  | AI-usage quartile (low to high) | Avg monthly-equivalent price |
  |---|---|
  | 1 | $46 |
  | 2 | $58 |
  | 3 | $97 |
  | 4 | $168 |

  Much of this is just plan tier. Team customers use roughly 10× the tokens of Starter customers. It also measures AI-feature usage, not learning activity, and heavy AI use costs us money, so it isn't evidence that engaged learners are our best customers.
- **By acquisition channel:** lessons completed per user (about 26–32) and average price per customer ($86–96) both vary little across channels, and the two don't rank the channels the same way. Referral is lowest on both, but the gaps are small. This is a weak, channel-level signal at best.

## What I'd need
A `user_id`↔`customer_id` mapping, or `customer_id` on the events. With that, I'd compare lessons completed and sessions per user against revenue, margin and retention per customer.

## Caveats for when the link exists
- `events.csv` has about 3,000 duplicate events from `web_v2_mirror` (Aug–Sep 2026). Use only `source = app` to avoid inflating engagement for those months.
- Users only exist from June 2026, so long-tenured customers would have no engagement history.

=== B38 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**This export can't answer that directly.** Engagement data (`users.csv`, `events.csv`, IDs `U#####`) and billing data (`mrr_snapshots.csv`, `payments.csv`, IDs `C#####`) have no shared key. I can't tell which learner is which paying customer. The only coarse view I can build, by acquisition channel, shows no relationship, but it is too weak to call it "no".

| Acquisition channel | Active learners, last 28 days (n) | Mean active lesson days | Share power (12+ days) | Paying customers, Nov 2026 (n) | Mean monthly revenue per customer |
|---|---|---|---|---|---|
| content | 383 | 7.6 | 22% | 243 | $84.63 |
| paid_search | 416 | 7.4 | 19% | 253 | $91.01 |
| paid_social | 243 | 7.5 | 22% | 150 | $91.74 |
| referral | 141 | 7.2 | 17% | 106 | $82.64 |

Reading: engagement is nearly flat across channels (7.2–7.6 days). Revenue per customer varies only $83–92 and does not follow engagement. Content has the highest power share but the second-lowest revenue. With four data points, this is not evidence either way.

**Why no direct join is possible**
- The `U`/`C` IDs are different namespaces. Matching on the numeric part gives 28% channel agreement across 1,051 pairs, which is the chance level for 4 channels. So the numbers are not a hidden mapping.
- Customers go back to Jan 2025, but learner signups only start 2026-06-01, so most customers pre-date the learner data.

**Definitions:** Active learner = signed up before 2026-11-02 (1,699 eligible) with at least one `lesson_completed` on a distinct day in the last 28 complete days (2026-11-02 to 2026-11-29), `source = app` only (the `web_v2_mirror` duplicates are excluded). Tiers use the 1,183 active learners as the denominator. The other 516 eligible learners had zero days. Revenue = Nov 2026 `plan_price`, with annual prices divided by 12.

**Caveats**
1. Channel averages are ecological. They can't show that engaged individuals pay more or less.
2. The learner data may cover only part of the customer base. 1,952 learners signed up versus 1,051 customers ever billed, and the data does not say whether learners are subscribers.
3. `events.csv` timestamps have mixed formats, and I parsed them as mixed. The mirror tracker is excluded.

**What would settle it:** a `user_id`↔`customer_id` mapping (or `customer_id` on the app events). Then it's a quick join of 28-day active days against current MRR and lifetime paid revenue (net of refunds). Can you get that mapping from engineering?

=== B39 | task x2-retention-curve ===
QUESTION: What does our retention curve look like? Give me Day 1, Day 7 and Day 30, and tell me whether it is flattening.
ANSWER:
# Retention curve

**Day 1: 31%, Day 7: 24%, Day 30: 20%.** Yes, the curve is flattening. It drops steeply in the first week and then levels off at roughly 18–20%.

Retention here means the share of new app users who were active (a session or a completed lesson) on exactly that day after signup. The base is all 1,952 users who signed up from June to November 2026.

| Day | Retained | Users in base |
|---|---|---|
| 1 | 31.1% | 1,952 |
| 3 | 27.6% | 1,952 |
| 7 | 24.0% | 1,945 |
| 14 | 21.6% | 1,863 |
| 30 | 19.7% | 1,661 |
| 60 | 19.1% | 1,331 |
| 90 | 18.2% | 980 |
| 120 | 17.7% | 663 |

## Is it flattening?
- **Days 1 to 7:** retention loses about 7 points, from 31% to 24%.
- **Days 7 to 30:** it loses a further 4 points.
- **Days 30 to 120:** it loses only about 2 points, from 19.7% to 17.7%. Single-day readings in this stretch wobble by about 1–2 points, so the exact shape is noisy, but there is no sign of continued decay.
- **Looser definition:** the share of users who come back at any point on or after day N shows the same pattern. It is 96% at Day 1, 84% at Day 7 and 68% at Day 30, then slows to about 61% at Day 120.
- **What it means:** roughly 1 in 5 users stays engaged. The main problem is losing about 70% of users after the first day, not slow churn later.

## Caveats
- **Cohort trend:** recent cohorts are no better than older ones. Day 7 is about 25% for June, July, September, October and November signups, and August dipped to 18%. Day 30 runs between 18% and 22% by month, with no clear trend.
- **Day 1 by month:** July was 38% and the later cohorts are about 29%. That looks like a small decline.
- **Channels:** Day 30 is similar across channels, about 18–21%. Referral is lowest at Day 1 (27%).
- **Immature cohorts:** each day-N figure only includes users who have had a full N days since signup before the 2026-11-30 export. That is why the base shrinks for later days, and why November signups don't appear in Day 30.
- **Duplicate events:** I used only the primary `app` tracker. The `web_v2_mirror` tracker re-sent some events in August and September, and those duplicates would have inflated activity.
- **Scope:** this is engagement retention for app users. It is not subscription (paying customer) retention, which comes from `mrr_snapshots.csv` and would be a different curve. I can produce that too.

=== B40 | task x4-engaged-vs-paying ===
QUESTION: Are our most engaged learners also our highest-paying customers?
ANSWER:
# Are our most engaged learners also our highest-paying customers?

**Short answer: the export can't tell us.** The learner-engagement data and the billing data have no shared identifier, so I can't say whether the same people are in both groups. I won't guess.

## Why it can't be answered directly
- Engagement (`events.csv`, `users.csv`) is keyed by `user_id` (U00001–U01952, 1,952 learners who signed up Jun–Nov 2026).
- Revenue (`mrr_snapshots.csv`, `payments.csv`) is keyed by `customer_id` (C00001–C01051, 1,051 customers, some billing since Jan 2025).
- No ID overlaps and there is no mapping table. Matching U00001 to C00001 by number would be invalid. Channel agreement under that pairing is 28%, about what random pairing gives, and many customers started billing long before any learner signed up.
- A customer may also not be the learner. Team plans presumably have many learners per paying account.

## What the data does show (indirect evidence only)
1. **By acquisition channel, there is no relationship.** Learners from paid_social and paid_search complete the most lessons, and referral learners the fewest. Average monthly price per customer follows no matching pattern. These are channel averages, not individuals, so this is only a weak signal.

| Channel | Learners | Mean lessons per learner | Mean monthly price per customer |
|---|---|---|---|
| content | 637 | 29.9 | $79.5 |
| paid_search | 685 | 30.4 | $85.6 |
| paid_social | 378 | 31.7 | $86.4 |
| referral | 252 | 26.4 | $80.5 |

   Lessons are `app`-source events only. I excluded the `web_v2_mirror` duplicates, which would inflate Aug–Sep counts.

2. **AI usage is the one engagement measure tied to customers (Nov 2026, 752 customers), but it mostly reflects plan.** Median tokens are about 1.1M for Starter, 2.8M for Pro and 11.5M for Team. Customers in the top usage quartile pay about $168 per month on average, against about $46 in the bottom quartile (Spearman 0.61 across all customers). That is largely because Team and Pro customers use more AI. Within a plan the price is fixed, so it can't show whether heavier users pay more. AI usage also isn't learning engagement.

## What I'd need
A `user_id` to `customer_id` mapping, or a customer ID on the learner records. With it, I'd compare lessons and sessions per learner against each customer's revenue, within plan so that a Team plan doesn't drive the result on its own. I'd also check whether engagement predicts retention and upgrades, which usually matters more than price paid.
