# Measurement traps

Each trap below is common across products and warehouses. The examples are
fictional (Acme Learning). Use this list as an adversarial review before a number
leaves the team.

| Trap | What it looks like | How to catch it |
|---|---|---|
| **Wrong layer** | Reading a raw replica or an intermediate table that keeps (or drops) rows the modeled table treats differently | Use the layer the data team designates; write why if you don't; reconcile totals with it |
| **Incomplete source** | Study frequency looks low because the mobile app and the messaging channel log to a different place than the web app | List every surface where the behavior happens and confirm each is in the source |
| **Wrong join key** | A plausible-looking rate that is many times too low because a profile id was joined to a table keyed by account id, with no error | Join sanity check: count both sides and the match |
| **Wrong denominator** | A share measured on one recent cohort quoted as if it described the whole active base | Write the denominator in the sentence; say which "active" |
| **Event ≠ reality** | Plan name on a checkout event shows the page's default plan, not the plan bought | Read what was sold from the subscription table; QA events against domain tables |
| **Absence read as fact** | "Nobody hits the usage limit" when the limit event only started being logged last month; "missing link in a bridge table means a one-off purchase" | Check when tracking started; read what the documentation says an absence means |
| **Double counting** | Counting (user, entry point) pairs as users; summing two overlapping payment feeds | Check grain; count distinct the unit |
| **Null bucket** | A "single customer" with hundreds of subscriptions at the top of a ranking | Coalesce and inspect nulls before ranking |
| **Partial load** | Yesterday read early in the morning shows half the volume, or a source mix that flips once the slower feed lands | Check load timestamp; report only closed periods |
| **Current state instead of state at entry** | Trial conversion close to zero because converted users changed plan and left a "current plan = trial" filter | Classify by history (first charge, first plan) |
| **Same object assumed** | Conversion measured as "second charge on the same subscription" when upgrading creates a new subscription | Measure at the account level |
| **Censoring** | The newest cohort shows low conversion because its window has not closed | Exclude immature cohorts or mark them "in progress" |
| **Outcome leakage** | A "habit" marker built from activity that happens after the outcome window starts inflates the predicted retention | Make sure predictors are measured strictly before the outcome |
| **Series break** | A retention curve crossing a platform migration where old subscriptions were closed in bulk | Plot plan names and raw counts by month before any long cohort |
| **Field doesn't mean what its name suggests** | Dating churn by an "updated_at" column that changes for many reasons | Read column documentation; build events only from fields that promise them |
| **Fixed window for varying cycles** | "Paid in the last 35 days" marks every annual subscriber as not paying | Use each plan's own billing cycle plus a grace period |
| **Status ≠ fact** | "Active" status in the billing system taken as proof of payment | Confirm with a paid charge within the cycle |
| **Self-confirming segment** | Comparing payers and non-payers to show that paying causes retention | Use behavioral segments and a test |
| **Small-segment lift** | A 30% lift that applies to 5% of users quoted as if it moved the business | Report the effect on the whole base |
| **Reverse causality** | "Joining a study group causes retention" when retained people are the ones who join groups | Flip the arrow and test it; look at timing |
| **Mixed properties in one analytics view** | Marketing site and app traffic in the same web analytics property compared as if they were one funnel | Separate by hostname or stream |
| **Ad-platform conversions as revenue** | A browser purchase event that sees only part of sales, used as the revenue figure | Revenue only from the system of record |
| **Mix shift (Simpson's paradox)** | Overall conversion falls while every segment is flat, because traffic shifted toward a low-converting segment | Decompose into volume × mix × rate |
| **Confirmation bias** | The errors that last longest are those that support the analyst's hoped-for conclusion | Ask someone to try to break it; re-run sub-agent results yourself |

## The pattern

Almost none of these are arithmetic errors. They are errors of **source, key,
denominator, timing or interpretation of absence**. That is why the two
decisions that frame every analysis (where to measure, and what cannot be said)
matter more than the analysis between them.
