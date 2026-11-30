# Query hygiene and data-quality checks

Generic ANSI-style SQL. Table and column names are placeholders
(`analytics.lessons`, `analytics.accounts`); map them to your warehouse. Adjust
date functions to your dialect. All queries are read-only.

## 1. Habits

- **Describe the schema first.** List columns and types, then read the data
  team's documentation for each table: what the timestamp means (created,
  charged, settled?), which rows are excluded, the grain.
- **Go broad, then narrow.** Start with "daily count of X" before "X by weekday
  for monthly plans since the pricing change". The broad view shows breaks and
  the cut that matters.
- **Name CTEs after what they hold** (`first_paid_charge`, `cohort_members`), one
  step per CTE.
- **Count distinct the unit of analysis**, never `COUNT(*)` over rows whose grain
  you have not checked.
- **Aggregate in SQL.** Return counts and rates, not row-level personal data.
- **Pin the period** with explicit dates and state the time zone.
- **Read AI-written SQL before trusting it.** The real risk is a plausible query
  that answers a different question (e.g. filtering on the current plan instead
  of the plan at entry). Ways to check, cheapest first: read it; ask for a
  clause-by-clause explanation; run the join sanity check; ask the data team or
  a reviewer to re-run it.

## 2. Freshness: has the period finished loading?

```sql
SELECT MAX(loaded_at) AS last_load,
       COUNT(*)      AS rows_for_day
FROM analytics.charges
WHERE CAST(created_at AS DATE) = DATE '2026-11-29';
```

Compare `rows_for_day` with the same weekday in previous weeks. Know when the
pipeline usually finishes and do not report a day before then. Different sources
often load at different hours, so a partial day can also invert the mix between them.

## 3. Join sanity

```sql
WITH a AS (SELECT COUNT(DISTINCT account_id) n FROM analytics.accounts
           WHERE signup_date BETWEEN DATE '2026-10-01' AND DATE '2026-10-31'),
     b AS (SELECT COUNT(DISTINCT account_id) n FROM analytics.lessons),
     j AS (SELECT COUNT(DISTINCT ac.account_id) n
           FROM analytics.accounts ac
           JOIN analytics.lessons l ON l.account_id = ac.account_id
           WHERE ac.signup_date BETWEEN DATE '2026-10-01' AND DATE '2026-10-31')
SELECT a.n AS left_side, b.n AS right_side, j.n AS matched FROM a, b, j;
```

If `matched` is nearly all of `left_side` or close to zero, suspect the key
before the data. Common causes: an id that looks like a customer id but is
unique per transaction; numeric versus UUID ids that never match (no error,
zero rows); joining on email or name instead of ids.

## 4. Grain and duplicates

```sql
SELECT account_id, COUNT(*) AS n
FROM analytics.checkout_sessions
GROUP BY account_id
HAVING COUNT(*) > 1
ORDER BY n DESC
LIMIT 20;
```

If one user can appear with several values of a dimension (several entry
points, several devices), counting (user, dimension) pairs double-counts users in
the total. Two sources that overlap (e.g. two payment feeds) also double-count when summed.

## 5. The null bucket

```sql
SELECT COALESCE(CAST(account_id AS VARCHAR), '(null)') AS account, COUNT(*) AS subs
FROM analytics.subscriptions
GROUP BY 1
ORDER BY subs DESC
LIMIT 10;
```

A "customer with hundreds of subscriptions" at the top of a list is usually the null bucket.

## 6. Series breaks

```sql
SELECT DATE_TRUNC('month', created_at) AS month, plan_name, COUNT(*) AS n
FROM analytics.subscriptions
GROUP BY 1, 2
ORDER BY 1, 3 DESC;
```

Look for migration plans, renamed plans or sudden appearances/disappearances.
A cohort dominated by migrated existing customers is not acquisition.

## 7. State at entry, not current state

Fields such as plan or status change over time. To classify a cohort, use the
history (first charge, first plan) rather than today's value:

```sql
-- Trial conversion: any paid charge above the trial price by the same account
WITH trial_starts AS (
  SELECT account_id, MIN(charged_at) AS trial_at
  FROM analytics.charges
  WHERE amount = 1.00 AND status = 'paid'          -- fictional trial price
  GROUP BY account_id
),
converted AS (
  SELECT DISTINCT t.account_id
  FROM trial_starts t
  JOIN analytics.charges c
    ON c.account_id = t.account_id
   AND c.status = 'paid'
   AND c.amount > 1.00
   AND c.charged_at > t.trial_at
   AND c.charged_at <= t.trial_at + INTERVAL '30' DAY
)
SELECT COUNT(*) AS trials,
       COUNT(cv.account_id) AS converted,
       1.0 * COUNT(cv.account_id) / COUNT(*) AS conversion
FROM trial_starts t
LEFT JOIN converted cv ON cv.account_id = t.account_id
WHERE t.trial_at < CURRENT_DATE - INTERVAL '30' DAY;  -- only matured cohorts
```

The last line is the maturity rule: cohorts still inside their window are left
out rather than counted as failures.

## 8. Cohort retention skeleton

```sql
WITH cohort AS (
  SELECT account_id, DATE_TRUNC('week', signup_at) AS cohort_week, signup_at
  FROM analytics.accounts
  WHERE is_test = FALSE
),
activity AS (
  SELECT DISTINCT account_id, completed_at FROM analytics.lessons
)
SELECT c.cohort_week,
       FLOOR(DATE_DIFF('day', c.signup_at, a.completed_at) / 7) AS week_n,
       COUNT(DISTINCT a.account_id) AS active
FROM cohort c
JOIN activity a ON a.account_id = c.account_id AND a.completed_at >= c.signup_at
GROUP BY 1, 2;
```

Divide by cohort size in the BI tool or a final CTE, and blank out cells whose
week has not fully elapsed.

## 9. Lift / risk ratio input

```sql
WITH base AS (
  SELECT c.account_id,
         MAX(CASE WHEN f.used_at <= c.signup_at + INTERVAL '7' DAY THEN 1 ELSE 0 END) AS adopted_7d,
         MAX(CASE WHEN l.completed_at BETWEEN c.signup_at + INTERVAL '56' DAY
                                         AND c.signup_at + INTERVAL '62' DAY THEN 1 ELSE 0 END) AS active_wk8
  FROM analytics.accounts c
  LEFT JOIN analytics.flashcard_use f ON f.account_id = c.account_id
  LEFT JOIN analytics.lessons l       ON l.account_id = c.account_id
  WHERE c.signup_at < CURRENT_DATE - INTERVAL '63' DAY
  GROUP BY c.account_id
)
SELECT adopted_7d, COUNT(*) AS n, AVG(active_wk8) AS retained
FROM base GROUP BY adopted_7d;
```

Risk ratio = retained(adopted) / retained(not adopted). Make sure the
adoption marker cannot be set by activity that happens after the outcome
window starts (outcome leakage).

## 10. Daily series for an XmR chart

```sql
SELECT CAST(started_at AS DATE) AS day,
       COUNT(DISTINCT account_id) AS starters,
       COUNT(DISTINCT CASE WHEN completed THEN account_id END) AS completers
FROM analytics.checkout_sessions
WHERE started_at >= CURRENT_DATE - INTERVAL '35' DAY
  AND started_at <  CURRENT_DATE              -- exclude today's partial day
GROUP BY 1 ORDER BY 1;
```
