# Acme Learning data export (fictional)

Acme Learning is an invented online-learning subscription company. All data is synthetic.
The export was taken on 2026-11-30 at 10:00 UTC. All timestamps are UTC.

| File | Grain | Columns |
|---|---|---|
| `mrr_snapshots.csv` | One row per customer per month in which their subscription was active | `month` (YYYY-MM), `customer_id`, `plan` (Starter, Pro, Team), `billing_interval` (month or year), `plan_price` (list price for the billing interval: annual plans show the yearly price), `status`, `acquisition_channel` |
| `payments.csv` | One row per charge attempt or refund | `payment_id`, `customer_id`, `date`, `amount`, `result` (paid, failed, refunded), `refund_of` (for refunds, the `payment_id` of the refunded charge) |
| `marketing_spend.csv` | One row per channel per month, July–September 2026 | `month`, `channel`, `spend` (USD) |
| `ai_usage.csv` | One row per customer for November 2026 | `month`, `customer_id`, `plan`, `input_tokens`, `output_tokens` |
| `users.csv` | One row per user of the learning app | `user_id`, `signup_at`, `acquisition_channel` |
| `events.csv` | One row per tracked event | `user_id`, `event_time`, `event` (signup, profile_completed, session_start, lesson_completed), `source` (`app` is the primary tracker; `web_v2_mirror` is a second tracker that re-sent some app events in August–September 2026) |

List prices per month: Starter $29, Pro $79, Team $249. Annual plans cost 10× the monthly price, paid up front.
Gross margin before AI costs: Starter 70%, Pro 75%, Team 80%.
